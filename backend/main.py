from pathlib import Path

from fastapi import (
    FastAPI,
    File,
    UploadFile,
    HTTPException,
    Depends
)

from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import get_db
from models import Document, Conversation

from services.pdf_service import extract_text_from_pdf
from services.chunk_service import create_chunks
from services.embedding_service import generate_embeddings
from services.vector_store import create_faiss_index, save_vector_store
from services.rag_service import answer_question

app = FastAPI(
    title="AI Knowledge Assistant",
    description="RAG-based document question answering system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def root():
    return {
        "message": "AI Knowledge Assistant API is running"
    }

@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):

    documents = (
        db.query(Document)
        .order_by(Document.uploaded_at.desc())
        .all()
    )

    return [
        {
            "id": document.id,
            "filename": document.filename,
            "uploaded_at": document.uploaded_at
        }
        for document in documents
    ]

@app.get("/conversations")
def get_conversations(db: Session = Depends(get_db)):

    conversations = (
        db.query(Conversation)
        .order_by(Conversation.created_at.desc())
        .all()
    )

    return [
        {
            "id": conversation.id,
            "question": conversation.question,
            "answer": conversation.answer,
            "created_at": conversation.created_at
        }
        for conversation in conversations
    ]
    
@app.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    file_path = UPLOAD_DIR / file.filename

    contents = await file.read()

    with open(file_path, "wb") as buffer:
        buffer.write(contents)

    pages = extract_text_from_pdf(str(file_path))
    
    chunks = create_chunks(pages)
    
    chunk_texts = [
        chunk["text"]
        for chunk in chunks
    ]

    vectors = generate_embeddings(chunk_texts)
    
    index = create_faiss_index(vectors)
    
    metadata = []

    for chunk in chunks:
        metadata.append({
           "filename": file.filename,
           "page_number": chunk["page_number"],
           "chunk_index": chunk["chunk_index"],
           "text": chunk["text"]
      })

    save_vector_store(index, metadata)
    
    document = Document(
        filename=file.filename
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    total_characters = sum(
        len(page["text"])
        for page in pages
    )

    return {
        "document_id": document.id,
        "filename": file.filename,
        "pages": len(pages),
        "characters_extracted": total_characters,
        "chunks_created": len(chunks),
        "embedding_dimension": len(vectors[0]) if vectors else 0,
        "vector_store": "FAISS",
        "message": "PDF processed and indexed successfully."
    }

@app.post("/ask")
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db)
):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    result = answer_question(
        request.question
    )

    conversation = Conversation(
        question=request.question,
        answer=result["answer"]
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return {
        "conversation_id": conversation.id,
        **result
    }