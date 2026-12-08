\# Politique de chiffrement — Meridian Santé



\## Chiffrement au repos

Toutes les données stockées, y compris les bases de données et les sauvegardes, sont chiffrées avec AES-256. Les clés sont gérées via un coffre-fort logiciel (HashiCorp Vault) et renouvelées tous les 12 mois.



\## Chiffrement en transit

Toute communication entre les services, et entre les clients et nos serveurs, utilise TLS 1.3 au minimum. TLS 1.0 et 1.1 sont désactivés sur l'ensemble de l'infrastructure.



\## Gestion des clés

Les clés de chiffrement ne sont jamais stockées en clair dans le code ou les fichiers de configuration. L'accès aux clés est restreint à l'équipe infrastructure, avec authentification multifacteur obligatoire.

