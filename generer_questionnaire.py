"""Génère le questionnaire de test (Excel) et les réponses attendues (JSON)."""
import json

import pandas as pd

QUESTIONS = [
    ("Les données sont-elles chiffrées au repos ?", "politique_chiffrement.md"),
    ("Quel algorithme de chiffrement est utilisé pour les données stockées ?", "politique_chiffrement.md"),
    ("Les communications sont-elles chiffrées en transit ?", "politique_chiffrement.md"),
    ("Quelle version minimale de TLS est exigée ?", "politique_chiffrement.md"),
    ("Comment les clés de chiffrement sont-elles gérées ?", "politique_chiffrement.md"),
    ("À quelle fréquence les clés sont-elles renouvelées ?", "politique_chiffrement.md"),
    ("L'authentification multifacteur est-elle obligatoire ?", "politique_controle_acces.md"),
    ("Quel principe régit l'attribution des accès ?", "politique_controle_acces.md"),
    ("À quelle fréquence les accès sont-ils revus ?", "politique_controle_acces.md"),
    ("Le partage de comptes administrateurs est-il autorisé ?", "politique_controle_acces.md"),
    ("Sous quel délai les accès d'un employé parti sont-ils révoqués ?", "politique_controle_acces.md"),
    ("Les actions administrateur sont-elles journalisées ?", "politique_controle_acces.md"),
    ("Comment les incidents de sécurité sont-ils détectés ?", "reponse_incident.md"),
    ("Quel est le délai de notification en cas de violation de données ?", "reponse_incident.md"),
    ("Une équipe de réponse aux incidents est-elle disponible en permanence ?", "reponse_incident.md"),
    ("À quelle fréquence des exercices de simulation d'incident sont-ils menés ?", "reponse_incident.md"),
    ("Un canal de communication dédié est-il ouvert avec les clients en cas d'incident ?", "reponse_incident.md"),
    ("L'entreprise est-elle certifiée ISO 27001 ?", "conformite_certifications.md"),
    ("Un délégué à la protection des données est-il désigné ?", "conformite_certifications.md"),
    ("Des tests d'intrusion externes sont-ils réalisés ?", "conformite_certifications.md"),
    ("À quelle fréquence les tests d'intrusion sont-ils réalisés ?", "conformite_certifications.md"),
    ("Les sauvegardes sont-elles chiffrées ?", "conformite_certifications.md"),
    ("À quelle fréquence les sauvegardes sont-elles effectuées ?", "conformite_certifications.md"),
    ("Un test de restauration des sauvegardes est-il effectué ?", "conformite_certifications.md"),
    ("Quel est le nom de l'outil de supervision utilisé (SIEM) ?", "reponse_incident.md"),
]

df = pd.DataFrame({"Question": [q for q, _ in QUESTIONS]})
df.to_excel("data/questionnaire_test.xlsx", index=False)
print(f"{len(df)} questions écrites dans data/questionnaire_test.xlsx")

with open("data/reponses_attendues.json", "w", encoding="utf-8") as f:
    json.dump(
        [{"question": q, "source_attendue": src} for q, src in QUESTIONS],
        f, ensure_ascii=False, indent=2,
    )
print("Sources attendues écrites dans data/reponses_attendues.json")