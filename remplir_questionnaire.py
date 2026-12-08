"""Remplit un questionnaire Excel qui contient une colonne Question."""
import pathlib
import sys

import pandas as pd

from generer_reponse import repondre

# Par défaut, le questionnaire de test. Sinon, le fichier donné en argument.
fichier_entree = sys.argv[1] if len(sys.argv) > 1 else "data/questionnaire_test.xlsx"
questionnaire = pd.read_excel(fichier_entree)

reponses, sources, confiances = [], [], []
for question in questionnaire["Question"]:
    resultat = repondre(question)
    reponses.append(resultat["reponse"])
    sources.append(resultat["source"])
    confiances.append(resultat["confiance"])
    print(f"{len(reponses)}/{len(questionnaire)} traitée")

questionnaire["Réponse"] = reponses
questionnaire["Source"] = sources
questionnaire["Confiance"] = confiances

pathlib.Path("resultats").mkdir(exist_ok=True)
questionnaire.to_excel("resultats/questionnaire_rempli.xlsx", index=False)
print("Questionnaire rempli : resultats/questionnaire_rempli.xlsx")