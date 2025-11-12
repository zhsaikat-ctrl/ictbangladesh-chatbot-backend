from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.utils import embed, insert_document, retrieve, chat_with_model
from app.database import init_db
import docx
import fitz
import io

# ==========================================================
# Router Initialization
# ==========================================================
api = APIRouter()

# Initialize database table (if not exists)
init_db()


# ==========================================================
# Health Check
# ==========================================================
@api.get("/ping")
def ping():
    """Check if the API and DB are working properly."""
    return {
        "ok": True,
        "message": "🚀 ICTBangladesh Chatbot (Ollama + PostgreSQL) is active"
    }


# ==========================================================
# Upload Files (TXT, DOCX, PDF) & Save to PostgreSQL
# ==========================================================
@api.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):
    """
    Upload multiple files → Extract text → Generate embedding → Save to PostgreSQL
    """
    inserted = 0
    errors = []

    for file in files:
        filename = file.filename.lower()
        content = ""

        try:
            # ---------------------
            # Read text content
            # ---------------------
            if filename.endswith(".txt"):
                content = (await file.read()).decode("utf-8", errors="ignore")

            elif filename.endswith(".docx"):
                doc = docx.Document(io.BytesIO(await file.read()))
                content = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

            elif filename.endswith(".pdf"):
                pdf_bytes = await file.read()
                pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
                for page in pdf:
                    content += page.get_text("text")
                pdf.close()

            else:
                raise HTTPException(status_code=400, detail=f"❌ Unsupported file type: {filename}")

            # ---------------------
            # Generate embedding
            # ---------------------
            emb = embed(content)
            if not emb:
                raise ValueError("Embedding generation failed.")

            # ---------------------
            # Save to database
            # ---------------------
            insert_document(filename, content, emb)
            inserted += 1

        except Exception as e:
            errors.append({filename: str(e)})

    status_msg = f"✅ {inserted} files uploaded successfully"
    if errors:
        status_msg += f" | ⚠️ {len(errors)} files failed"

    return {
        "status": status_msg,
        "uploaded_files": inserted,
        "errors": errors
    }


# ==========================================================
# Chat with Document Context
# ==========================================================
@api.post("/chat")
def chat(payload: dict):
    """
    Chat endpoint that retrieves similar documents and generates a contextual reply.
    """
    message = payload.get("message")
    session_id = payload.get("session_id", "default")

    if not message:
        raise HTTPException(status_code=400, detail="Missing 'message' field.")

    # ---------------------
    # Retrieve similar docs
    # ---------------------
    retrieved_docs = retrieve(message)
    context_text = "\n\n".join([d["content"] for d in retrieved_docs]) if retrieved_docs else ""

    # ---------------------
    # Build final prompt
    # ---------------------
    if context_text:
        prompt = f"""তোমার নিচের ডকুমেন্ট থেকে প্রাসঙ্গিক তথ্য নিয়ে উত্তর দাও:

{context_text}

এখন প্রশ্ন: {message}
"""
    else:
        prompt = message

    # ---------------------
    # Chat with model
    # ---------------------
    response = chat_with_model(prompt, session_id=session_id)

    return {
        "session_id": session_id,
        "query": message,
        "context_used": bool(context_text),
        "context_docs": len(retrieved_docs),
        "response": response,
    }
