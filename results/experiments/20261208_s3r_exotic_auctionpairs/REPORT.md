# H1-464 · AUCTIONPAIRS : 18 jours communs, aucune paire XML complète

Dans [l’inventaire 2017–21](../20261208_s3r_d1_auctionladder/REPORT.md), deux et sept ans partagent 18 dates d’adjudication. Sur les trois dates préselectionnées, le lot borné de requêtes a rencontré un délai d’expiration ; un seul fichier exploitable a été capturé, le [sept ans du 29 janvier 2019](https://www.treasurydirect.gov/xml/R_20190129_3.xml). Son ratio concorde et son champ `ReleaseTime` indique 13:01, une minute après la clôture compétitive à 13:00, sans fuseau explicite.

Cela porte à cinq les fichiers de résultat distincts contrôlés dans cette série. Il n’y a pas de mesure d’écart entre maturités, puisque les cinq autres captures ne sont pas complètes. Ne pas assimiler absence de capture et absence d’archive, ni inventer d’heure pour compléter la paire. Aucun modèle et aucune jointure UTC.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_exotic/auctionpairs_h1_464.py), [empreintes et agrégats](metrics.json). Deux répliques de la capture partielle sont identiques. `python research/s3r_exotic/auctionpairs_h1_464.py` nécessite les réponses D1-379 et le cache partiel ; `--fetch` relance au plus six requêtes et conserve le statut de chaque tentative.
