# Nasdaq-100 : le test de durée n’a pas pu démarrer

[Protocole](PROTOCOL.md). La seule requête autorisée vers le [CSV FRED borné du 1er janvier 1995 au 31 décembre 2021](https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQ100&cosd=1995-01-01&coed=2021-12-31) a répondu **HTTP 403**. Aucun fichier validé, aucune observation lue. Pas de nouvelle tentative ni de remplacement a posteriori par QQQ, une archive non bornée ou une source différente.

La procédure de calcul préparée n’a pas été exécutée. Aucun score, aucune conclusion sur l’effet de la durée. Ne reprendre qu’avec une source admissible explicitement préenregistrée et une série bornée avant 2022. GLD reste un contrôle distinct.