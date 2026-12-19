# EPU quotidien : le premier export millésimé n'a pas répondu

Le [protocole](PROTOCOL.md) limitait l'audit à trois versions ALFRED de `USEPUINDXD` en novembre–décembre 2021. Le premier appel, version du 24 novembre, a expiré après **10 secondes** sans fichier (curl 28). Les deux appels suivants n'ont pas été lancés. Requête bornée : [CSV du 24 novembre](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=USEPUINDXD&cosd=2021-11-15&coed=2021-12-08&vintage_date=2021-11-24).

**Décision :** garder [la distinction des définitions quotidienne et mensuelle](../20261219_world_epu_daily_monthly/REPORT.md), sans conclure sur leur délais de publication. Pas de valeur vérifiée ni de calcul de décalage. Le timeout ne signifie pas que les données n'existent pas ; ne pas relancer en série. Aucun score ni accès à la réserve.
