"""Vérifie qu'Ollama, les deux modèles et ChromaDB fonctionnent."""
import chromadb
import ollama

from config import CHAT_MODEL, EMBED_MODEL

emb = ollama.embed(model=EMBED_MODEL, input="Les données sont chiffrées au repos.")
print(f"Embeddings OK : vecteur de {len(emb['embeddings'][0])} nombres")

rep = ollama.chat(
    model=CHAT_MODEL,
    messages=[{"role": "user", "content": "En une phrase, qu'est-ce qu'une politique de sécurité ?"}],
)
print("Modèle OK :", rep["message"]["content"])

chromadb.EphemeralClient()
print("ChromaDB OK")