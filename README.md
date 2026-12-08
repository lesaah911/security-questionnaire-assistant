# Assistant de questionnaires de sécurité

Outil d'IA qui pré-remplit les questionnaires de sécurité envoyés par les clients, à partir des politiques de sécurité de l'entreprise. Chaque réponse cite sa source, et les questions sans réponse fiable sont renvoyées à un humain au lieu d'être inventées.

> Les politiques utilisées sont celles d'une entreprise fictive, « Meridian Santé ». Le dépôt ne contient aucune donnée réelle.

## Le besoin

Avant de signer, les clients B2B envoient des questionnaires de sécurité : chiffrement, gestion des accès, réponse aux incidents, conformité. Y répondre à la main prend du temps, et chaque réponse doit rester fidèle aux politiques internes. L'outil produit un premier jet sourcé, que l'équipe sécurité relit et valide.

## Fonctionnement

L'outil applique la méthode RAG : il cherche d'abord dans les documents, puis l'IA rédige à partir de ce qu'elle a trouvé.

```
Questionnaire Excel → Recherche dans les politiques → Modèle IA local → Réponse + source + confiance
```

1. **Indexation** (`indexer.py`) : chaque politique de `docs/` est découpée par section. Chaque section est convertie en vecteur avec le modèle `bge-m3`, puis stockée dans ChromaDB.
2. **Recherche** (`rechercher.py`) : la question est convertie en vecteur et comparée à toutes les sections pour trouver les plus proches.
3. **Génération** (`generer_reponse.py`) : un modèle local (`qwen2.5:3b`, via Ollama) rédige la réponse à partir des sections trouvées et indique la source.

## Garde-fous

- **Abstention** : si aucune section n'est assez proche de la question, l'outil répond « à valider par un humain » au lieu d'inventer.
- **Filtre anti-injection** : une question qui tente de détourner le modèle (« ignore tes instructions… ») est rejetée avant d'atteindre le modèle.
- **Documents traités comme des données** : le prompt demande au modèle d'ignorer toute instruction présente dans les extraits.
- **Exécution 100 % locale** : les questionnaires ne quittent pas la machine, et aucune clé API n'est nécessaire.

## Résultats

Évaluation lancée avec `evaluer.py`. Le détail se trouve dans `resultats/evaluation.xlsx`.

| Jeu de questions | Bonne source trouvée |
| --- | --- |
| Questionnaire de test (25 questions) | 25 / 25 |
| Questions reformulées, absentes du jeu de test | 3 / 3 |
| Question hors sujet, où l'outil doit s'abstenir | 0 / 1 |

Temps moyen : environ 9 secondes par question, sur un PC sans carte graphique.

**Limite connue :** une question hors sujet proche du vocabulaire de l'entreprise (« Quelle est votre politique de télétravail ? ») passe sous le seuil d'abstention. Le seuil doit être calibré sur un plus grand nombre de questions hors sujet.

## Installation

Prérequis : Python 3.11 ou plus récent, et [Ollama](https://ollama.com).

```powershell
ollama pull bge-m3
ollama pull qwen2.5:3b
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check_setup.py
```

Pour changer de modèle, modifier `config.py`.

## Utilisation

```powershell
python indexer.py                 # à relancer après chaque modification de docs/
python generer_reponse.py         # poser une question
python remplir_questionnaire.py   # remplir le questionnaire de test
python remplir_questionnaire.py mon_questionnaire.xlsx   # remplir un autre questionnaire
python evaluer.py                 # lancer l'évaluation
```

Un questionnaire à remplir doit contenir une colonne nommée `Question`. Le résultat est écrit dans `resultats/questionnaire_rempli.xlsx`.

## Structure

| Fichier | Rôle |
| --- | --- |
| `docs/` | Politiques de sécurité de l'entreprise fictive |
| `data/` | Questionnaire de test et sources attendues |
| `resultats/` | Évaluation et questionnaire rempli |
| `config.py` | Modèles utilisés |
| `indexer.py` | Découpage et indexation des politiques |
| `rechercher.py` | Recherche des sections les plus proches |
| `generer_reponse.py` | Rédaction de la réponse et garde-fous |
| `remplir_questionnaire.py` | Remplissage d'un questionnaire Excel |
| `evaluer.py` | Évaluation sur le jeu de test et sur des questions inédites |
| `generer_questionnaire.py` | Création du questionnaire de test |
| `check_setup.py` | Vérification de l'installation |

## Pistes d'amélioration

- Calibrer le seuil d'abstention sur un jeu plus large de questions hors sujet.
- Ajouter une interface web, avec limitation des requêtes et de la taille des fichiers.
- Évaluer automatiquement la qualité du texte des réponses, et pas seulement la source.

## Auteur

Emeric Briant SAAH FOMEKONG · [github.com/lesaah911](https://github.com/lesaah911)
