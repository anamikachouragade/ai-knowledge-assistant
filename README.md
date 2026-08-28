# AI Knowledge Assistant

A full-stack Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions grounded in their content.

## Features

- PDF document upload
- PDF text extraction
- Intelligent text chunking
- Sentence Transformer embeddings
- FAISS vector search
- Local LLM inference using Ollama
- Source/page citations
- PostgreSQL document persistence
- Conversation history
- React frontend
- FastAPI REST API
- Docker support

## Architecture

React
↓
FastAPI
↓
PDF Processing → Embeddings → FAISS
↓
Question → Retrieval → Ollama
↓
Answer + Sources
↓
PostgreSQL

## Tech Stack

### Frontend
- React
- Vite

### Backend
- Python
- FastAPI
- LangChain

### AI
- Sentence Transformers
- FAISS
- Ollama
- LLM

### Database
- PostgreSQL
- SQLAlchemy

### DevOps
- Docker
- Git

## How RAG Works

1. User uploads a PDF.
2. The backend extracts text from the document.
3. Text is divided into smaller chunks.
4. Each chunk is converted into an embedding.
5. Embeddings are stored in FAISS.
6. User asks a question.
7. The question is converted into an embedding.
8. FAISS retrieves the most relevant chunks.
9. Retrieved chunks are passed as context to the LLM.
10. Ollama generates a grounded response.
11. Relevant source pages are returned with the answer.

## Local Setup

### Backend

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt