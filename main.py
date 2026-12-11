"""Keyword search over INVENTED sample entries (demo data)."""
from fastapi import FastAPI

app = FastAPI(title="Document Search Demo")
DOCS = [{"id": "S-1", "text": "Sample guide to password reset"},
        {"id": "S-2", "text": "Sample guide to server restart"}]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search(q: str):
    words = q.lower().split()
    return [d for d in DOCS if any(w in d["text"].lower().split() for w in words)]
