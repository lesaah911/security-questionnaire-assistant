"""Découpe les documents de docs/ en sections et les indexe dans ChromaDB."""
import pathlib

import chromadb
import ollama

from config import EMBED_MODEL

DOSSIER_DOCS = pathlib.Path("docs")
DOSSIER_INDEX = "chroma_db"


def decouper_en_sections(texte):
    """Coupe un fichier markdown en sections, une par titre '##'."""
    morceaux_bruts = texte.split("\n## ")
    sections = []
    for morceau in morceaux_bruts:
        morceau = morceau.strip()
        if not morceau.startswith("#"):
            morceau = "## " + morceau  # on remet le titre perdu par le split
        if len(morceau) > 20:  # on ignore les bouts vides ou trop courts
            sections.append(morceau)
    return sections


def indexer_documents():
    client = chromadb.PersistentClient(path=DOSSIER_INDEX)

    # on repart de zéro à chaque fois, pour ne pas dupliquer les sections
    noms_existants = [c.name for c in client.list_collections()]
    if "politiques" in noms_existants:
        client.delete_collection("politiques")
    collection = client.create_collection("politiques")

    id_compteur = 0
    for fichier in DOSSIER_DOCS.glob("*.md"):
        texte = fichier.read_text(encoding="utf-8")
        for section in decouper_en_sections(texte):
            vecteur = ollama.embed(model=EMBED_MODEL, input=section)["embeddings"][0]
            collection.add(
                ids=[str(id_compteur)],
                embeddings=[vecteur],
                documents=[section],
                metadatas=[{"fichier": fichier.name}],
            )
            id_compteur += 1

    print(f"{id_compteur} sections indexées dans {DOSSIER_INDEX}/")


if __name__ == "__main__":
    indexer_documents()
