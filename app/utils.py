import os
import json
import requests
from sqlalchemy.orm import Session
from app.database import SessionLocal, Document
from app.settings import settings

# ================================
# Ollama Configurations
# ================================
OLLAMA_API_BASE = settings.OLLAMA_BASE_URL  # ঠিক key
MODEL_NAME = settings.MODEL_NAME
MIN_SIM = settings.MIN_SIM


# ================================
# Generate Embedding using Ollama
# ================================
def embed(text: str):
    """Generate embedding vector using Ollama local API"""
    try:
        res = requests.post(
            f"{OLLAMA_API_BASE}/api/embeddings",
            json={"model": MODEL_NAME, "prompt": text},
            timeout=60
        )
        res.raise_for_status()
        data = res.json()
        return data.get("embedding", [])
    except Exception as e:
        print("[❌ Embedding Error]", e)
        return []


# ================================
# Insert Document into Database
# ================================
def insert_document(filename: str, content: str, emb: list):
    """Save document and its embedding into PostgreSQL"""
    db = SessionLocal()
    try:
        doc = Document(
            filename=filename,
            content=content,
            embedding=json.dumps(emb)
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)
        print(f"✅ Document inserted: {filename}")
        return doc.id
    except Exception as e:
        print(f"[❌ Insert Error] {e}")
        db.rollback()
    finally:
        db.close()


# ================================
# Retrieve Similar Documents
# ================================
def retrieve(query: str):
    """Retrieve semantically similar documents"""
    emb = embed(query)
    if not emb:
        return []

    db = SessionLocal()
    results = []
    try:
        docs = db.query(Document).all()
        for doc in docs:
            doc_emb = json.loads(doc.embedding)
            # simple cosine-like similarity
            sim = sum(a * b for a, b in zip(emb[:100], doc_emb[:100])) / 100
            if sim >= MIN_SIM:
                results.append({
                    "filename": doc.filename,
                    "content": doc.content[:500],
                    "similarity": round(sim, 3),
                })
        results = sorted(results, key=lambda x: x["similarity"], reverse=True)
        print(f"🔍 Retrieved {len(results)} similar docs.")
        return results
    except Exception as e:
        print(f"[❌ Retrieval Error] {e}")
        return []
    finally:
        db.close()


# ================================
# Generate Chat Response (Gemma3)
# ================================
def chat_with_model(prompt: str, session_id: str = "default"):
    """Send user query to Ollama LLM and get response"""
    try:
        res = requests.post(
            f"{OLLAMA_API_BASE}/api/chat",
            json={
                "model": MODEL_NAME,
                "messages": [{"role": "user", "content": prompt}],
                "stream": False
            },
            timeout=120
        )
        res.raise_for_status()
        data = res.json()
        if "message" in data and "content" in data["message"]:
            return data["message"]["content"].strip()
        elif "response" in data:
            return data["response"].strip()
        else:
            return "⚠️ Unexpected response format from Ollama."
    except Exception as e:
        return f"❌ Chat Error: {e}"
