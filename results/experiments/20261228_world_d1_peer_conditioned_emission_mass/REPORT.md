# J+1 · masses d'émissions conditionnées par les pairs

**Le verrou de détection se retrouve sur plusieurs actifs.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/7639b3a47376d5adaf2744e60ca5707c164ed350/results/experiments/20261228_world_d1_peer_conditioned_emission_mass/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, 3 124 fixtures, 96 évaluations causales et 8 oracles séparés, deux replays SHA256 b8401ae5bbda59eedeafa91b092ea8148354c5f74870bf4e4903bf09cc9139a4. 17536 contrôles de marginale directionnelle, mêmes grilles 330/365 puis 695/731. Aucun accès réserve.

| Bras BTC | 2019 BA | 2020–21 BA | Δ réponses nettes vs LAST 2020–21 |
|---|---:|---:|---:|
| LAST | 51,005 | 57,362 | 0 |
| COUNT | 51,968 | 59,011 | 10 |
| POOL-TOP1 | 51,288 | 57,187 | -1 |
| POOL-EXCLUSIVE | 52,983 | 56,960 | -3 |
| RANGE-TOP1 | 51,288 | 57,187 | -1 |
| RANGE-EXCLUSIVE | 52,700 | 56,709 | -5 |
| ABS-TOP1 | 51,288 | 57,187 | -1 |
| ABS-EXCLUSIVE | 52,700 | 56,810 | -4 |
| LAG-RANGE-TOP1 | 51,288 | 57,187 | -1 |
| LAG-RANGE-EXCLUSIVE | 53,232 | 56,835 | -4 |
| COUNT-TOP1 | 51,288 | 57,337 | 0 |
| COUNT-EXCLUSIVE | 52,717 | 57,086 | -2 |
| ORACLE | 55,642 | 61,250 | 29 |

BTC 2020–21 : RANGE-TOP1 identifie 643/731 types E au total (87,962 %), mais 4/79 vrais exclusifs seulement (5,063 % de rappel), 4/7 sélections. RANGE-EXCLUSIVE sélectionne 393, 69/79 corrects, précision 17,557 %, et perd cinq réponses face à LAST. Abs et retard font aussi bien ou légèrement mieux. COUNT direct à 59,011 % sur ces origines reste supérieur à tous les décodeurs causaux. Le modèle de masse pooled du CSV précédent a plus de TRAIN ; ne pas confondre sa légère différence de score avec effet de source ou de méthode.

| Actif / période | LAST | COUNT | Oracle E vrai (non causal) | Nombre de vrais E exclusifs |
|---|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,968 | 55,642 | 35 |
| ETH 2019 | 56,510 | 53,396 | 60,576 | 39 |
| XRP 2019 | 58,100 | 56,689 | 63,273 | 33 |
| LTC 2019 | 53,709 | 54,332 | 58,093 | 32 |
| BTC 2020–21 | 57,362 | 59,011 | 61,250 | 79 |
| ETH 2020–21 | 55,271 | 55,506 | 60,135 | 76 |
| XRP 2020–21 | 56,684 | 57,029 | 60,884 | 65 |
| LTC 2020–21 | 53,245 | 51,533 | 56,462 | 64 |

Le vrai E dépasse localement 60 % dans cinq des huit fenêtres (BTC 2020/21, ETH et XRP dans les deux fenêtres). Même un oracle exploite donc la structure d'émission hors BTC ; **aucune des versions causales n'atteint 60 %**. Ne pas confondre l'événement conditionnel connu après fermeture et une caractéristique ex ante. L'ajout d'activité relative des pairs au mélange de masses n'améliore pas le détecteur, malgré des E correctement classés plus nombreux dans certains bras forcés. La question ouverte demeure la précision/coverage à l'instant de décision, non le meilleur nom de grammaire. Aucun ordre, aucune promotion.
