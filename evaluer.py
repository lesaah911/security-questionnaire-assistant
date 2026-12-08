"""Évalue l'assistant sur le questionnaire de test et sur des questions inédites."""
import json
import pathlib
import time

import pandas as pd

from generer_reponse import repondre

# Questions reformulées, absentes du jeu de test. La dernière est hors sujet :
# l'outil doit s'abstenir, donc la source attendue est None.
QUESTIONS_INEDITES = [
    {"question": "Utilisez-vous un chiffrement fort pour les données hébergées ?", "source_attendue": "politique_chiffrement.md"},
    {"question": "Que deviennent les accès d'un salarié qui quitte la société ?", "source_attendue": "politique_controle_acces.md"},
    {"question": "Disposez-vous d'une certification de sécurité reconnue ?", "source_attendue": "conformite_certifications.md"},
    {"question": "Quelle est votre politique de télétravail ?", "source_attendue": None},
]


def evaluer(questions, nom):
    lignes = []
    for item in questions:
        debut = time.time()
        resultat = repondre(item["question"])
        duree = round(time.time() - debut, 1)
        lignes.append({
            "Question": item["question"],
            "Réponse": resultat["reponse"],
            "Source trouvée": resultat["source"],
            "Source attendue": item["source_attendue"],
            "Bonne source": resultat["source"] == item["source_attendue"],
            "Confiance": resultat["confiance"],
            "Durée (s)": duree,
        })
        print(f"[{len(lignes)}/{len(questions)}] {item['question'][:60]}")

    tableau = pd.DataFrame(lignes)
    taux = round(100 * tableau["Bonne source"].mean())
    print(f"\n{nom} : {taux} % de bonnes sources sur {len(tableau)} questions")
    print(tableau["Confiance"].value_counts().to_string())
    print(f"Durée moyenne : {tableau['Durée (s)'].mean():.1f} s par question\n")
    return tableau


if __name__ == "__main__":
    with open("data/reponses_attendues.json", encoding="utf-8") as f:
        jeu_de_test = json.load(f)

    test = evaluer(jeu_de_test, "Jeu de test")
    inedites = evaluer(QUESTIONS_INEDITES, "Questions inédites")

    pathlib.Path("resultats").mkdir(exist_ok=True)
    with pd.ExcelWriter("resultats/evaluation.xlsx") as fichier:
        test.to_excel(fichier, sheet_name="Jeu de test", index=False)
        inedites.to_excel(fichier, sheet_name="Questions inédites", index=False)
    print("Détail écrit dans resultats/evaluation.xlsx")