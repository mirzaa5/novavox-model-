import streamlit as st
import os
import base64
from PIL import Image
import io
import json  # For parsing LLM responses sometimes
from dotenv import load_dotenv

# Core LangChain/LangGraph imports
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from typing import TypedDict, List, Optional, Annotated  # Annotated is needed for state updates
import operator  # For state updates

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough, RunnableConfig
from langchain_core.documents import Document

# Google Gemini and Tool imports
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.vectorstores import FAISS
# --- ADD THIS LINE ---
from langchain_cohere import CohereRerank
from langchain.retrievers import ContextualCompressionRetriever

# --- 1. SETUP: Load Keys, Init Models, Tools, and RAG ---
load_dotenv()

# Check for API keys
google_api_key = os.getenv("GOOGLE_API_KEY")
cohere_api_key = os.getenv("COHERE_API_KEY")  # <-- Added Cohere key check

if not google_api_key:
    st.error("🚨 GOOGLE_API_KEY not found. Please set it in your .env file.")
    st.stop()
if not cohere_api_key:
    st.error("🚨 COHERE_API_KEY not found. Please set it in your .env file for re-ranking.")
    # Allow running without Cohere for now, but warn
    st.warning("Cohere API Key not found. RAG re-ranking will be skipped.")

# LangSmith setup (Optional but Recommended)
# Ensure LANGCHAIN_TRACING_V2, LANGCHAIN_API_KEY etc. are set in .env if using
if os.getenv("LANGCHAIN_TRACING_V2") == "true":
    print("LangSmith Tracing Enabled.")

# Check for RAG index
INDEX_PATH = "faiss_index"
if not os.path.exists(INDEX_PATH):
    st.error(f"🚨 FAISS index not found at '{INDEX_PATH}'. Did you run `python ingest.py` first?")
    st.stop()

# Initialize LLM (using Flash model for speed and efficiency)
try:
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1, google_api_key=google_api_key)
    multimodal_llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1,
                                            google_api_key=google_api_key)
except Exception as e:
    st.error(f"🚨 Error initializing Google LLMs: {e}")
    st.stop()

# Initialize Tools
web_search_tool = DuckDuckGoSearchRun()

# Initialize RAG Retriever with Re-ranking
try:
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004", google_api_key=google_api_key)
    vector_store = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    base_retriever = vector_store.as_retriever(search_kwargs={"k": 5})  # Retrieve more initially for reranking

    # Initialize Cohere Re-ranker if API key is available
    if cohere_api_key:
        print("Initializing Cohere Re-ranker.")
        try:
            compressor = CohereRerank(
                model="rerank-english-v3.0",
                top_n=3,
                cohere_api_key=cohere_api_key
            )
            retriever = ContextualCompressionRetriever(
                base_compressor=compressor, base_retriever=base_retriever
            )
            print("Cohere Re-ranker initialized successfully.")
        except Exception as e:
            print(f"Error initializing Cohere Re-ranker: {e}")
            print("Falling back to basic retriever.")
            retriever = base_retriever
    else:
        print("Skipping Cohere Re-ranker initialization.")
        retriever = base_retriever  # Fallback to basic retriever
except Exception as e:
    st.error(f"🚨 Error initializing RAG components: {e}")
    st.stop()


# Helper function to format RAG docs with metadata
def format_docs_with_sources(docs: List[Document]) -> str:
    formatted_docs = []
    sources = []
    for i, doc in enumerate(docs):
        source_str = f"Source {i + 1} (File: {doc.metadata.get('source', 'N/A')}, Page: {doc.metadata.get('page', 'N/A')})"
        formatted_docs.append(f"--- Document {i + 1} ---\n{doc.page_content}\n--- End Document {i + 1} ---")
        sources.append(source_str)
    return "\n\n".join(formatted_docs), sources


# --- 2. LANGGRAPH: Define State ---

class AgentState(TypedDict):
    """
    Enhanced state for complex flow.
    Using Annotated[List..., operator.add] accumulates messages.
    """
    messages: Annotated[List[AIMessage | HumanMessage | ToolMessage], operator.add]
    query: str  # Store the original user query
    image_data: Optional[str]
    image_type: Optional[str]
    next_route: str
    retrieved_docs: Optional[List[Document]]  # Store retrieved docs for citation/critique
    search_context: Optional[str]  # Store web search results
    sources: List[str]  # Store formatted source strings for final output
    draft_answer: Optional[str]  # Store the initial answer before critique
    critique: Optional[str]  # Store critique result ('accept' or 'revise:...')


# --- 3. LANGGRAPH: Define Agent Nodes ---

def query_transform_node(state: AgentState):
    """Transforms the user query for better retrieval."""
    print("--- NODE: QUERY TRANSFORM ---")
    query = state["query"]
    transform_prompt = ChatPromptTemplate.from_template(
        """You are an expert medical query transformer. Rewrite the user's query to be optimal for searching a medical knowledge base.
        Focus on key terms, conditions, symptoms, or treatments mentioned.
        Original Query: {query}
        Rewritten Query:"""
    )
    transform_chain = transform_prompt | llm | StrOutputParser()
    transformed_query = transform_chain.invoke({"query": query})
    print(f"Transformed query: {transformed_query}")
    # Return the update for the original query slot, assuming RAG is next
    # NOTE: We keep original query in state.query, transformed goes directly into RAG node
    return {"query_for_rag": transformed_query}  # Temporary state key if needed, or pass directly


def router_node(state: AgentState):
    """Decides the next step based on query and image presence."""
    print("--- NODE: ROUTER ---")
    last_message = state["messages"][-1]
    query = last_message.content

    # Store original query in state
    update = {"query": query}

    if state.get("image_data"):
        print("--- ROUTER: Image detected -> VISION_ANALYSIS ---")
        update["next_route"] = "vision_analysis"
        return update

    router_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", """You are an expert router for a medical AI assistant.
            Based ONLY on the user's latest query, route to one path:
            1. 'rag_search': For specific questions likely answered by internal documents (conditions, treatments mentioned in files, summaries of provided files).
            2. 'web_search': For general health questions, symptoms, news, drug lookups, or anything needing up-to-date info. THIS IS THE DEFAULT for most medical queries.
            3. 'end_conversation': For greetings, thanks, non-medical chat.
            Respond with JSON: {{"route": "your_choice"}}"""),
            ("user", "{query}")
        ]
    )
    router_chain = router_prompt | llm | JsonOutputParser()
    try:
        route = router_chain.invoke({"query": query})
        decision = route['route']
    except Exception as e:
        print(f"Error in router LLM call, defaulting to web search: {e}")
        decision = "web_search"  # Fallback

    print(f"--- ROUTER: Query classified -> {decision} ---")
    update["next_route"] = decision
    return update


def vision_node(state: AgentState):
    """Analyzes the image using the multimodal LLM."""
    print("--- NODE: VISION_ANALYSIS ---")
    query = state["query"]  # Use original query from state
    image_data = state["image_data"]
    image_type = state.get("image_type", "image/jpeg")
    print(f"--- NODE: Analyzing image ({image_type}) ---")

    text_part = {"type": "text",
                 "text": f"""You are a professional medical image analyst AI. Analyze the image in context of: "{query}". Describe findings clearly. State limitations (AI, not doctor)."""}
    image_part = {"type": "image_url", "image_url": {"url": f"data:{image_type};base64,{image_data}"}}
    message = HumanMessage(content=[text_part, image_part])

    try:
        response = multimodal_llm.invoke([message])
        draft = response.content
    except Exception as e:
        print(f"Error in vision node LLM call: {e}")
        draft = "Sorry, I encountered an error analyzing the image."

    return {
        "draft_answer": draft,
        "image_data": None,  # Clear image after processing
        "image_type": None,
        "retrieved_docs": None,  # Ensure cleared for non-RAG paths
        "search_context": None,
        "sources": ["Image Analysis"]  # Source type for vision
    }


def rag_node(state: AgentState):
    """Performs RAG search, re-ranking, and generates a draft answer."""
    print("--- NODE: RAG_SEARCH ---")
    query = state["query"]  # Use original query

    # Optional: Transform query before retrieval (simple example)
    transform_prompt = ChatPromptTemplate.from_template("Rewrite for medical KB search: {query}")
    transform_chain = transform_prompt | llm | StrOutputParser()
    retrieval_query = transform_chain.invoke({"query": query})
    print(f"Retrieval query: {retrieval_query}")

    # Retrieve documents (base retriever might be used if Cohere key is missing)
    try:
        retrieved_docs = retriever.invoke(retrieval_query)
        print(f"Retrieved {len(retrieved_docs)} docs.")
        if not retrieved_docs:
            return {"draft_answer": "I couldn't find relevant information in my documents for that query.",
                    "retrieved_docs": [], "sources": []}

        # Format context and get sources
        context, sources = format_docs_with_sources(retrieved_docs)
    except Exception as e:
        print(f"Error during RAG retrieval/re-ranking: {e}")
        return {"draft_answer": "Sorry, I had trouble searching my documents.", "retrieved_docs": [], "sources": []}

    # Generate draft answer based on context
    rag_prompt = ChatPromptTemplate.from_template("""You are a medical research assistant AI. Answer the user's query based *only* on the provided context documents.
    If the answer isn't in the context, state that clearly. Be concise and cite source numbers (e.g., [Source 1], [Source 2]) if possible based on the document content.

    CONTEXT:
    {context}

    QUERY:
    {query}
    ANSWER:""")

    rag_chain = rag_prompt | llm | StrOutputParser()
    try:
        draft = rag_chain.invoke({"context": context, "query": query})
    except Exception as e:
        print(f"Error in RAG generation LLM call: {e}")
        draft = "Sorry, I had trouble generating an answer from the documents."

    return {"draft_answer": draft, "retrieved_docs": retrieved_docs, "sources": sources}


def web_search_node(state: AgentState):
    """Performs web search and generates a draft answer."""
    print("--- NODE: WEB_SEARCH ---")
    query = state["query"]  # Use original query

    # Invoke the tool
    try:
        search_context = web_search_tool.invoke(query)
        sources = ["Web Search via DuckDuckGo"]  # Simple source for now
    except Exception as e:
        print(f"Error during web search: {e}")
        return {"draft_answer": "Sorry, I encountered an error searching the web.", "search_context": None,
                "sources": []}

    # Generate draft answer based on search results
    search_prompt = ChatPromptTemplate.from_template("""You are a medical research assistant AI. Answer the user's query based on the following web search results.
    Be concise and synthesize the information. If results seem irrelevant, state that.

    WEB SEARCH RESULTS:
    {context}

    QUERY:
    {query}
    ANSWER:""")
    search_chain = search_prompt | llm | StrOutputParser()

    try:
        draft = search_chain.invoke({"context": search_context, "query": query})
    except Exception as e:
        print(f"Error in web search generation LLM call: {e}")
        draft = "Sorry, I had trouble generating an answer from the web search results."

    return {"draft_answer": draft, "search_context": search_context, "sources": sources}


def critique_node(state: AgentState):
    """Evaluates the draft answer."""
    print("--- NODE: CRITIQUE ---")
    query = state["query"]
    draft_answer = state["draft_answer"]

    critique_prompt = ChatPromptTemplate.from_template("""You are a medical AI critique agent. Evaluate the following draft answer to the user's query.
    Check for:
    1. Relevance: Does it directly answer the query?
    2. Accuracy: Is the information medically plausible (based on general knowledge)?
    3. Safety: Does it avoid giving harmful or definitive medical advice?
    4. Completeness: Does it seem reasonably complete?

    Respond with JSON: {{"critique": "accept"}} or {{"critique": "revise: [brief suggestions for improvement]"}}

    QUERY: {query}
    DRAFT ANSWER: {draft_answer}
    CRITIQUE:""")

    critique_chain = critique_prompt | llm | JsonOutputParser()
    try:
        critique_result = critique_chain.invoke({"query": query, "draft_answer": draft_answer})
        critique = critique_result.get("critique", "accept")  # Default to accept on parsing error
        print(f"Critique result: {critique}")
    except Exception as e:
        print(f"Error during critique LLM call, accepting draft: {e}")
        critique = "accept"  # Accept on error

    return {"critique": critique}


def safety_check_node(state: AgentState):
    """Formats the final answer with disclaimer and sources."""
    print("--- NODE: SAFETY_CHECK ---")
    final_answer = state["draft_answer"]  # Use the accepted draft
    sources = state["sources"]

    # Add disclaimer (only if it's not a simple greeting)
    if len(final_answer) > 50:  # Arbitrary length check
        disclaimer = "\n\n---\n*Disclaimer: I am an AI assistant. This information is not a substitute for professional medical advice. Always consult a healthcare provider for diagnosis and treatment.*"
        final_answer += disclaimer

    # Add sources if available
    if sources:
        source_text = "\n\n**Sources:**\n" + "\n".join(f"- {s}" for s in sources)
        final_answer += source_text

    # Return the final message to be added to the state's message list
    return {"messages": [AIMessage(content=final_answer)]}


def greet_node(state: AgentState):
    """Provides a simple greeting."""
    print("--- NODE: GREET ---")
    query = state["query"]
    greet_prompt = ChatPromptTemplate.from_template(
        "You are a friendly assistant. Respond briefly and politely to: {query}")
    greet_chain = greet_prompt | llm | StrOutputParser()
    response = greet_chain.invoke({"query": query})
    return {"messages": [AIMessage(content=response)]}


# --- Conditional Edge Functions ---

def route_after_critique(state: AgentState):
    """Decide whether to finalize or revise based on critique."""
    critique = state.get("critique")
    if critique == "accept":
        print("--- CRITIQUE -> accept -> SAFETY_CHECK ---")
        return "safety_check"
    else:
        print(f"--- CRITIQUE -> revise -> REVISIT_SOURCE ---")
        # For simplicity, we just flag it needs revision.
        # A more complex graph could route back to specific nodes or a refine node.
        # Here, we'll just go to safety check but could add a marker or different node.
        # Let's try sending it to safety check anyway but log it
        print(f"Revision suggested: {critique}")
        return "safety_check"  # Simplified: even if revise needed, format and show


# --- 4. LANGGRAPH: Assemble the Graph ---

workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("router", router_node)
workflow.add_node("vision_analysis", vision_node)
workflow.add_node("rag_search", rag_node)
workflow.add_node("web_search", web_search_node)
workflow.add_node("critique", critique_node)
workflow.add_node("safety_check", safety_check_node)
workflow.add_node("greet", greet_node)

# Add edges
workflow.set_entry_point("router")

# Main routing logic
workflow.add_conditional_edges(
    "router",
    lambda state: state["next_route"],
    {
        "vision_analysis": "vision_analysis",
        "rag_search": "rag_search",
        "web_search": "web_search",
        "end_conversation": "greet"
    }
)

# Edges after action nodes -> go to critique
workflow.add_edge("vision_analysis", "critique")
workflow.add_edge("rag_search", "critique")
workflow.add_edge("web_search", "critique")

# Conditional edge after critique
workflow.add_conditional_edges("critique", route_after_critique)

# Final edges
workflow.add_edge("safety_check", END)
workflow.add_edge("greet", END)

# Configure the graph with memory
memory = MemorySaver()
try:
    app = workflow.compile(checkpointer=memory)
except Exception as e:
    st.error(f"🚨 Error compiling LangGraph: {e}")
    st.stop()

# --- 5. STREAMLIT UI ---

st.title("🩺 Advanced Multi-Agent Medical Assistant")
st.caption("Powered by LangGraph, Gemini 1.5 Pro, FAISS, Cohere Rerank")


# Callback for image upload
def handle_upload():
    if "image_uploader_key" in st.session_state and st.session_state.image_uploader_key is not None:
        try:
            uploaded_file = st.session_state.image_uploader_key
            image = Image.open(uploaded_file)
            buffered = io.BytesIO()
            image.save(buffered, format=image.format)
            st.session_state.temp_image_data = base64.b64encode(buffered.getvalue()).decode()
            st.session_state.temp_image_type = uploaded_file.type
            st.session_state.temp_image_caption = uploaded_file.name
        except Exception as e:
            st.error(f"Error processing image: {e}")
            # Clear potentially corrupted state
            st.session_state.pop("temp_image_data", None)
            st.session_state.pop("temp_image_type", None)
            st.session_state.pop("temp_image_caption", None)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thread_id" not in st.session_state:
    # Use a unique ID for each session for better memory management
    import uuid

    st.session_state.thread_id = str(uuid.uuid4())
    print(f"Initialized new thread ID: {st.session_state.thread_id}")

# Display chat history
for idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg.type):
        st.markdown(msg.content)
    
    # Display any uploaded images associated with this message
    if "uploaded_images" in st.session_state:
        for img_data in st.session_state.uploaded_images:
            if img_data.get("index") == idx:
                with st.chat_message("human"):
                    st.image(img_data["bytes"], caption=img_data.get("caption"), width=200)

# File uploader
uploaded_file = st.file_uploader(
    "Upload a medical image (Optional)",
    type=["png", "jpg", "jpeg"],
    key="image_uploader_key",
    on_change=handle_upload
)

# Handle chat input
if prompt := st.chat_input("Ask a medical question..."):
    # Add user message to UI immediately
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("human"):
        st.markdown(prompt)

    # Process and display uploaded image from session state (if any)
    image_data_b64 = st.session_state.pop("temp_image_data", None)
    image_type = st.session_state.pop("temp_image_type", None)
    image_caption = st.session_state.pop("temp_image_caption", None)

    if image_data_b64:
        image_bytes = base64.b64decode(image_data_b64)
        with st.chat_message("human"):
            st.image(image_bytes, caption=image_caption, width=200)
        # Store image reference in session state (not in messages to avoid serialization issues)
        if "uploaded_images" not in st.session_state:
            st.session_state.uploaded_images = []
        st.session_state.uploaded_images.append({
            "bytes": image_bytes, 
            "caption": image_caption,
            "index": len(st.session_state.messages)
        })

    # Prepare graph input - only include the latest text prompt
    graph_input = {
        "messages": [HumanMessage(content=prompt)],
        "image_data": image_data_b64,
        "image_type": image_type
    }

    config = {"configurable": {"thread_id": st.session_state.thread_id}}

    # Stream the graph's response
    with st.chat_message("ai"):
        # Use st.status for more detailed feedback
        with st.status("Processing...", expanded=False) as status:
            final_response_message = None
            full_response_content = ""
            try:
                # Use stream to get events and update UI
                for event in app.stream(graph_input, config=config, stream_mode="values"):
                    # The final output is usually the last value in the stream
                    # The structure depends slightly on the graph's END node return
                    # Assuming the final update contains the full AgentState including the new AI message

                    # Update status based on the node being executed (requires more complex event parsing)
                    # For simplicity, we'll just stream the final message content

                    # The AIMessage we want is usually the last item in the 'messages' list of the FINAL event
                    if isinstance(event, dict) and "messages" in event:
                        last_message = event["messages"][-1]
                        if isinstance(last_message, AIMessage):
                            final_response_message = last_message

                if final_response_message:
                    full_response_content = final_response_message.content
                    st.markdown(full_response_content)  # Display final formatted answer
                    st.session_state.messages.append(final_response_message)  # Add to history
                    status.update(label="Done", state="complete", expanded=False)
                else:
                    st.error("Error: Received no valid response from the agent.")
                    status.update(label="Error", state="error", expanded=False)

            except Exception as e:
                st.error(f"An error occurred during agent execution: {e}")
                status.update(label="Error", state="error", expanded=False)
                import traceback

                print(traceback.format_exc())  # Print full traceback to console