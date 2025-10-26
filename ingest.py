import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document  # <-- Import Document

# --- CONFIGURATION ---
PDF_DIRECTORY = "data"
INDEX_PATH = "faiss_index"

def create_vector_db():
    """Reads all PDFs, extracts metadata, splits them, and saves to FAISS."""

    # 0. Load API Key
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in .env file.")
        return

    # 1. Load Documents with Metadata
    print(f"Loading documents from '{PDF_DIRECTORY}'...")
    all_docs = []
    for (dirpath, _, filenames) in os.walk(PDF_DIRECTORY):
        for file in filenames:
            if file.lower().endswith('.pdf'):
                file_path = os.path.join(dirpath, file)
                try:
                    loader = PyPDFLoader(file_path)
                    docs = loader.load()
                    # Add filename as source metadata to each page document
                    for doc in docs:
                        doc.metadata["source"] = file
                        # PyPDFLoader usually adds 'page' metadata automatically
                    all_docs.extend(docs)
                    print(f"  - Loaded {file} ({len(docs)} pages)")
                except Exception as e:
                    print(f"  - Error loading {file}: {e}")

    if not all_docs:
        print("No PDF documents found or loaded. Please add valid PDFs to the 'data' folder or subfolders.")
        return

    # 2. Split Documents (Metadata is preserved by default)
    print("Splitting documents...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150, # Increased overlap slightly
        length_function=len
    )
    split_texts = text_splitter.split_documents(all_docs)
    print(f"Split into {len(split_texts)} chunks.")

    # Check if metadata is present after splitting
    if split_texts and not split_texts[0].metadata.get("source"):
         print("Warning: Metadata (source file) might be missing after splitting.")
    elif split_texts:
        print(f"Sample metadata from first chunk: {split_texts[0].metadata}")


    # 3. Create Embeddings
    print("Initializing embedding model...")
    try:
        embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004", google_api_key=api_key)
    except Exception as e:
        print(f"Error initializing embedding model: {e}")
        return

    # 4. Create and Save FAISS Index
    print("Creating FAISS index... (This may take a moment)")
    try:
        db = FAISS.from_documents(split_texts, embeddings)
        db.save_local(INDEX_PATH)
    except Exception as e:
        print(f"Error creating or saving FAISS index: {e}")
        return

    print(f"\n--- SUCCESS ---")
    print(f"Vector database created and saved to '{INDEX_PATH}'.")
    print("You can now run the main application: streamlit run app.py")


if __name__ == "__main__":
    create_vector_db()