# Volume signé contre carnet, à origines BTC H+1 identiques

Contrôle supplémentaire sur les [trois journées déjà utilisées](THREE_DAY_TRANSFER.md), sans sélectionner une nouvelle fenêtre ni changer le modèle. Le volume signé des transactions à marge d'une minute obtient **66,79 %** sur les 48 heures MONITOR : exactement le même score équilibré que le témoin activité/fraîcheur, avec des décisions différentes. Les deux jours vont en sens opposés : **52,22 %** en 2020 et **81,82 %** en 2021, contre **64,44 % / 70,98 %** pour le témoin. Il n'y a pas d'avantage robuste.

| Variante | Score groupé | Changements | Corrections / erreurs ajoutées vs CUT |
|---|---:|---:|---:|
| CUT local | 66,43 % | 0 | 0 / 0 |
| Activité/fraîcheur | 66,79 % | 7 | 3 / 4 |
| + volume signé à 1 min | 66,79 % | 9 | 5 / 4 |
| + volume signé à 5 min | 65,71 % | 8 | 4 / 4 |
| + OFI et volume signé à 1 min | 57,50 % | 11 | 3 / 8 |

**Définition et contrôle.** Fichiers Tardis BitMEX XBTUSD `trades` pour 2019/2020/2021, 1er novembre, acheteur/vendeur selon `side` et montants positifs, signe agrégé par heure et normalisé par le volume total. Horloge de disponibilité : capture locale, pas horloge de l'échange. Contrairement aux fichiers de cotations, les deux champs diffèrent sur toutes les **1 020 088** transactions des trois journées. Cela ne démontre pas à lui seul la qualité de l'horloge de l'échange. 24 heures TRAIN en 2019, mêmes 48 cibles et même témoin que l'essai carnet ; marge à cinq minutes uniquement sur le volume signé. Fichiers publics pinés par empreintes. L'assemblage simultané des deux signaux n'apporte rien sur ce lot.

C'est une **réanalyse exploratoire du même support**, pas une réplication indépendante. Garder la distinction transactions/carnet et la comparabilité des origines ; ne promouvoir ni le score du jour 2021 ni un seuil optimisé ici. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 signed-trade-transfer.py <racine CUT> <dossier Tardis>` avec les archives cotation `tardis-YYYY-complete.gz` et transaction `trades-YYYY.gz`. [Agrégats](signed-trade-metrics.json). Aucune cible de la réserve, aucune cotation ou transaction individuelle publiée.
