"""Cherche les sections les plus proches d'une question donnée."""
import chromadb
import ollama

from config import EMBED_MODEL

DOSSIER_INDEX = "chroma_db"


def chercher(question, nombre_resultats=3):
    """Renvoie les sections les plus proches de la question, avec leur fichier source."""
    client = chromadb.PersistentClient(path=DOSSIER_INDEX)
    collection = client.get_collection("politiques")

    vecteur_question = ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0]
    resultats = collection.query(query_embeddings=[vecteur_question], n_results=nombre_resultats)
    sections_trouvees = []
    for texte, meta, distance in zip(
        resultats["documents"][0], resultats["metadatas"][0], resultats["distances"][0]
    ):
        sections_trouvees.append({"texte": texte, "fichier": meta["fichier"], "distance": distance})
    return sections_trouvees    
  
  

if __name__ == "__main__":
    question = input("Pose ta question : ")
    for section in chercher(question):
        print(f"\n--- trouvé dans {section['fichier']} ---")
        print(section["texte"])