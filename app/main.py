# ==========================================================
#  📦 ICTBangladesh Chatbot Backend (FastAPI + Ollama + PostgreSQL)
# ==========================================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import api
from app.settings import settings

# ==========================================================
#  🚀 FastAPI Application Configuration
# ==========================================================
app = FastAPI(
    title=settings.APP_NAME or "ICTBangladesh Chatbot",
    version="1.0.0",
    description="💬 FastAPI chatbot integrated with local Ollama (Gemma3) + PostgreSQL",
    debug=settings.APP_DEBUG,
)

# ==========================================================
#  🌐 Middleware (CORS Setup)
# ==========================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ✅ সব ফ্রন্টএন্ড (localhost / 127.0.0.1 / mobile) থেকে access অনুমোদন
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
#  🔗 API Routers
# ==========================================================
app.include_router(api, prefix="/api", tags=["Chatbot API"])

# ==========================================================
#  🩺 Root Endpoint (Health Check)
# ==========================================================
@app.get("/")
def root():
    """
    Root health check route for ICTBangladesh Chatbot.
    """
    return {
        "ok": True,
        "app": settings.APP_NAME,
        "env": settings.APP_ENV,
        "status": "✅ Gemma3 FastAPI Server is running perfectly!",
    }

# ==========================================================
#  ▶️ Entry Point (for direct run)
# ==========================================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST or "127.0.0.1",
        port=settings.PORT or 8000,
        reload=settings.APP_DEBUG,
    )
