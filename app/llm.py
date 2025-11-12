import httpx
from .settings import OLLAMA_BASE




def embed(text: str, model: str):
url = f"{OLLAMA_BASE}/api/embeddings"
with httpx.Client(timeout=60) as client:
r = client.post(url, json={"model": model, "prompt": text})
r.raise_for_status()
return r.json()["embedding"]




def generate(prompt: str, model: str):
url = f"{OLLAMA_BASE}/api/generate"
with httpx.Client(timeout=120) as client:
r = client.post(url, json={"model": model, "prompt": prompt, "stream": False})
r.raise_for_status()
return r.json().get("response", "")