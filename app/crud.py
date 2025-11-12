import json
from typing import Iterable
from .db import execute, fetch_all


# documents


def insert_document(content: str, embedding: list[float], metadata: dict | None = None):
execute(
"INSERT INTO documents (content, metadata, embedding) VALUES (%s, %s, %s)",
(content, json.dumps(metadata or {}), embedding),
)




def insert_many_documents(items: Iterable[tuple[str, dict | None, list[float]]]):
for content, meta, emb in items:
insert_document(content, emb, meta)


# faq_seed


def get_all_faq_seed():
return fetch_all("SELECT id, question, answer, tags FROM faq_seed ORDER BY id")


# sessions & messages


def ensure_session(session_id: str):
execute("INSERT INTO sessions (id) VALUES (%s) ON CONFLICT (id) DO NOTHING;", (session_id,))




def add_message(session_id: str, role: str, content: str):
execute("INSERT INTO messages (session_id, role, content) VALUES (%s, %s, %s);", (session_id, role, content))




def last_messages(session_id: str, limit_pairs: int):
rows = fetch_all(
"SELECT role, content FROM messages WHERE session_id=%s ORDER BY created_at DESC LIMIT %s",
(session_id, limit_pairs * 2),
)
rows.reverse()
return rows