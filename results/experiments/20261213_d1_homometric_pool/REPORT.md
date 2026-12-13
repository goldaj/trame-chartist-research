# D1 : mutualiser les rythmes ne suffit pas à rendre le triplet prédictif

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/` et lancer dans ce répertoire avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1` : `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Horloge, labels du mois évalué, repli et identité des résidus sur signatures sans variation vérifiés.

| Bras sur 1 826 jours (1 706 ajustables) | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Signature seule | 53,334 % | 0,248009 | 67 / 89 |
| Signature + résidu du vrai triplet | 53,351 % | 0,247958 | 76 / 98 |
| Signature + résidu tiré à paires identiques | 54,495 % | 0,247230 | 122 / 122 |
| Durée + moyenne de la classe | 53,919 % | 0,247943 | 57 / 68 |

Le triplet réel ne bat ni la référence (−1,170 pt, IC95 [−2,487 ; +0,053]), ni le résidu fictif (−1,144 pt, IC [−2,397 ; +0,087]). Face à la signature seule, +0,017 pt, IC [−0,480 ; +0,518]. Le tirage n’est pas une estimation d’une distribution de marché : il sert à séparer ce que l’on sait du triplet réel de ce que la durée et les paires permettent déjà. Le meilleur Brier du témoin aléatoire n’est pas un nouveau signal. Ne pas choisir un autre bin, une autre graine ou un autre triplet sur ce lot. Les propriétés de représentation synthétiques restent vraies et distinctes du pouvoir directionnel. Réserve fermée.
