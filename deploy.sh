#!/bin/bash

# Medical Agent Deployment Script
# This script helps you build, run, and deploy the Medical Agent

set -e

echo "=========================================="
echo "  Medical Agent - Deployment Script"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Check if .env file exists
if [ ! -f .env ]; then
    print_error ".env file not found!"
    echo "Creating .env from template..."
    if [ -f env_template.txt ]; then
        cp env_template.txt .env
        print_warning "Please edit .env and add your API keys!"
        exit 1
    else
        print_error "env_template.txt not found!"
        exit 1
    fi
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    print_error "Docker is not installed!"
    echo "Please install Docker from: https://docs.docker.com/get-docker/"
    exit 1
fi
print_success "Docker is installed"

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    print_error "Docker Compose is not installed!"
    echo "Please install Docker Compose"
    exit 1
fi
print_success "Docker Compose is installed"

# Parse command line arguments
COMMAND=${1:-help}

case $COMMAND in
    build)
        echo ""
        echo "Building Docker image..."
        docker-compose build
        print_success "Docker image built successfully!"
        ;;
    
    run)
        echo ""
        echo "Starting Medical Agent..."
        docker-compose up -d
        echo ""
        print_success "Medical Agent is running!"
        echo ""
        echo "Access your app at: http://localhost:8501"
        echo "View logs: docker-compose logs -f"
        ;;
    
    run-ngrok)
        echo ""
        echo "Starting Medical Agent with ngrok..."
        if [ -z "$NGROK_AUTHTOKEN" ]; then
            print_warning "NGROK_AUTHTOKEN not set in .env"
            echo "Get your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken"
            exit 1
        fi
        docker-compose --profile with-ngrok up -d
        echo ""
        print_success "Medical Agent with ngrok is running!"
        echo ""
        echo "Local access: http://localhost:8501"
        echo "ngrok dashboard: http://localhost:4040"
        echo ""
        echo "Waiting for ngrok to start..."
        sleep 5
        echo ""
        echo "Your public URL:"
        curl -s http://localhost:4040/api/tunnels | grep -o '"public_url":"https://[^"]*"' | head -1 | cut -d'"' -f4
        ;;
    
    stop)
        echo ""
        echo "Stopping Medical Agent..."
        docker-compose down
        print_success "Medical Agent stopped"
        ;;
    
    restart)
        echo ""
        echo "Restarting Medical Agent..."
        docker-compose restart
        print_success "Medical Agent restarted"
        ;;
    
    logs)
        echo ""
        echo "Showing logs (Ctrl+C to exit)..."
        docker-compose logs -f
        ;;
    
    clean)
        echo ""
        echo "Cleaning up Docker resources..."
        docker-compose down -v
        docker system prune -f
        print_success "Cleanup complete"
        ;;
    
    ingest)
        echo ""
        echo "Running PDF ingestion inside container..."
        docker-compose exec medical-agent python ingest.py
        print_success "Ingestion complete"
        ;;
    
    shell)
        echo ""
        echo "Opening shell in container..."
        docker-compose exec medical-agent /bin/bash
        ;;
    
    status)
        echo ""
        echo "Container status:"
        docker-compose ps
        ;;
    
    help|*)
        echo ""
        echo "Usage: ./deploy.sh [command]"
        echo ""
        echo "Commands:"
        echo "  build       - Build the Docker image"
        echo "  run         - Start the application"
        echo "  run-ngrok   - Start with ngrok for public access"
        echo "  stop        - Stop the application"
        echo "  restart     - Restart the application"
        echo "  logs        - View application logs"
        echo "  clean       - Clean up Docker resources"
        echo "  ingest      - Run PDF ingestion"
        echo "  shell       - Open shell in container"
        echo "  status      - Show container status"
        echo "  help        - Show this help message"
        echo ""
        echo "Examples:"
        echo "  ./deploy.sh build"
        echo "  ./deploy.sh run"
        echo "  ./deploy.sh logs"
        ;;
esac

