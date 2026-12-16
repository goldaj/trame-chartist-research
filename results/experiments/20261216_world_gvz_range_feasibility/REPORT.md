# WORLD — Le téléchargement partiel GVZ n’est pas honoré
Sur le [CSV annoncé par Cboe](https://www.cboe.com/tradable-products/vix/vix-historical-data/), la demande des octets 0–2047 a répondu **HTTP 200 sans `Content-Range`**, pas HTTP 206. Le code a fermé la connexion avant lecture du corps. Ce n'est pas une absence de données ni une preuve que l'origine, plutôt qu’un intermédiaire de transport, ignore la demande. Le chemin n'offre pas le bornage attendu dans cet environnement.

Aucun niveau extrait, aucun accès de réserve, et aucun score. Ne pas répéter ce GET à l’identique. Un futur essai devra s’appuyer sur une archive arrêtée avant 2022 ou un export/vintage dont le serveur honore les dates.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Réponse agrégée](results.json).
