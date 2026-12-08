"""Retire les antislashs qui ont été ajoutés par erreur devant les '#'."""
import pathlib

for fichier in pathlib.Path("docs").glob("*.md"):
    texte = fichier.read_text(encoding="utf-8")
    texte_corrige = texte.replace("\\#", "#")
    fichier.write_text(texte_corrige, encoding="utf-8")
    print(f"{fichier.name} corrigé")