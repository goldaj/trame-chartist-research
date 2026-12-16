# BTC J+1 : l’ordre des retournements dégrade la prédiction

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur **731 jours 2020–2021**, le token de retournements tombe à **53,33 %** de précision équilibrée, contre **56,32 %** pour TWIN. Il dégrade TWIN d’environ **2,99 points** et fait moins bien que les deux ordres témoins. 18 erreurs du repère corrigées, mais 41 nouvelles erreurs.

| Variante | 2020 | 2021 | Ensemble | Corrections / erreurs ajoutées |
|---|---:|---:|---:|---:|
| TWIN | 56,65 % | 55,70 % | 56,32 % | 0 / 0 |
| Retour et volatilité, sans découpage | 57,71 % | 55,98 % | 56,94 % | 9 / 5 |
| Retournements, ordre réel | 54,05 % | 52,43 % | 53,33 % | 18 / 41 |
| Retournements, ordre inversé | 56,11 % | 52,11 % | 54,16 % | 21 / 37 |
| Retournements, ordre permuté | 54,48 % | 54,88 % | 54,89 % | 25 / 35 |

La variante simple ajoute **0,63 point** sur ce lot, avec seulement quatre corrections nettes. À garder comme témoin d'une future comparaison préspécifiée, pas comme amélioration confirmée. L'échec porte sur cette représentation et ce modèle, pas sur tout découpage par événements.

1 091 origines TRAIN avant 2020 ; toutes les 731 origines MONITOR communes. Origine et marge prudente D1 reprises du benchmark : les derniers points clôturent au plus tard une minute avant l'origine, sur une grille de 24 incréments horaires répétée pour la veille de référence. Les permutations préservent rendement et volatilité, sans utiliser la réponse. Seuil de décision identique à TWIN (`score > prior`). Aucune donnée 2022–2026 accédée et aucun cas individuel publié.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine-des-caches-pre2022>`.
