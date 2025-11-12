import psycopg2
from psycopg2.extras import Json
from .settings import settings

# =====================================================
# 🧩 Database Connection
# =====================================================
def get_connection():
    """
    Create a PostgreSQL connection using DATABASE_URL from .env file.
    Example URL:
    postgresql://postgres:123456@localhost:5432/chatbot_db
    """
    try:
        conn = psycopg2.connect(settings.DATABASE_URL)
        return conn
    except Exception as e:
        print(f"[DB Error] Cannot connect to database: {e}")
        return None


# =====================================================
# 🏗️ Initialize Database (Table Creation)
# =====================================================
def init_db():
    """
    Initialize the 'documents' table if it doesn't already exist.
    This table will store text, embeddings, and optional metadata.
    """
    conn = get_connection()
    if not conn:
        print("❌ Database connection failed. Check DATABASE_URL in .env")
        return

    try:
        cur = conn.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id SERIAL PRIMARY KEY,
            content TEXT NOT NULL,
            embedding JSONB,
            metadata JSONB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)
        conn.commit()
        print("✅ Database initialized successfully.")
    except Exception as e:
        print(f"[DB Init Error] {e}")
    finally:
        cur.close()
        conn.close()


# =====================================================
# 📝 Insert Document into Database
# =====================================================
def insert_document(content: str, embedding: list, metadata: dict = None):
    """
    Insert a document into the database with its embedding and metadata.
    """
    conn = get_connection()
    if not conn:
        print("❌ Could not connect to DB for insert.")
        return

    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO documents (content, embedding, metadata) VALUES (%s, %s, %s);",
            (content, Json(embedding), Json(metadata or {}))
        )
        conn.commit()
        print(f"✅ Document inserted successfully: {content[:50]}...")
    except Exception as e:
        print(f"[DB Insert Error] {e}")
    finally:
        cur.close()
        conn.close()


# =====================================================
# 🔍 Retrieve All Documents
# =====================================================
def get_all_documents():
    """
    Retrieve all documents from the database.
    Returns a list of (id, content, embedding, metadata).
    """
    conn = get_connection()
    if not conn:
        print("❌ Could not connect to DB for retrieval.")
        return []

    try:
        cur = conn.cursor()
        cur.execute("SELECT id, content, embedding, metadata FROM documents;")
        rows = cur.fetchall()
        return rows
    except Exception as e:
        print(f"[DB Retrieve Error] {e}")
        return []
    finally:
        cur.close()
        conn.close()
