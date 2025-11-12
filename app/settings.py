import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Load variables from .env
load_dotenv()


class Settings(BaseSettings):
    """✅ Centralized project configuration using .env file"""

    # ==============================
    # FastAPI App Settings
    # ==============================
    APP_NAME: str = os.getenv("APP_NAME", "ICTBangladesh Chatbot")
    APP_ENV: str = os.getenv("APP_ENV", "development")
    APP_DEBUG: bool = os.getenv("APP_DEBUG", "True").lower() == "true"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))

    # ==============================
    # Database Settings
    # ==============================
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:123456@localhost:5432/chatbot_db"
    )

    # ==============================
    # Ollama / Local LLM Settings
    # ==============================
    USE_OLLAMA: bool = os.getenv("USE_OLLAMA", "true").lower() == "true"
    MODEL_NAME: str = os.getenv("MODEL_NAME", "gemma3:270m")  # ✅統一 নাম
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    # ==============================
    # Embedding / Similarity
    # ==============================
    EMBED_MODEL: str = os.getenv("EMBED_MODEL", "gemma3:270m")
    MIN_SIM: float = float(os.getenv("MIN_SIM", 0.75))
    HISTORY_TURNS: int = int(os.getenv("HISTORY_TURNS", 3))

    # ==============================
    # Logging
    # ==============================
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "info")

    class Config:
        env_file = ".env"
        case_sensitive = False


# ✅ Shared instance
settings = Settings()
