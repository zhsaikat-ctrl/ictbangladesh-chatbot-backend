from .llm import embed
from .db import fetch_all
from .settings import EMBED_MODEL, TOP_K




def retrieve(query_text: str, top_k: int = TOP_K):
q_emb = embed(query_text, EMBED_MODEL)
rows = fetch_all(
"""
SELECT id, content, 1 - (embedding <=> %s::vector) AS similarity
FROM documents
ORDER BY embedding <=> %s::vector ASC
LIMIT %s
""",
(q_emb, q_emb, top_k),
)
return [{"id": r[0], "content": r[1], "similarity": float(r[2])} for r in rows]