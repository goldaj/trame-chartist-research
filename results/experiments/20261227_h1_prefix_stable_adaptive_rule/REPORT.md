# Transfert H+1 de la règle adaptative à préfixe stable

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/17b36d0277b9b6668cc74d37435daa59f33153f2/results/experiments/20261227_h1_prefix_stable_adaptive_rule/PROTOCOL.md). 16 empreintes natives vérifiées, 8751 TRAIN 2018, 2910 DEV 2019, deux segments. 16388 tests de préfixe répliqués en Python, PASS. 7 ajustements/rejeux, durée/règle J+1 transférées sans optimisation. 

| Bras | BA % | Borne gain vs LAST pp | Décisions modifiées | Réparations / dommages | Cellules TRAIN occupées |
|---|---:|---:|---:|---:|---:|
| LAST | 56.004 | 0.000 | 0 | 0 / 0 | 2 |
| FIX2-STATE | 56.004 | 0.000 | 0 | 0 / 0 | 6 |
| FIX4-STATE | 56.004 | 0.000 | 0 | 0 / 0 | 14 |
| DYN-STATE | 54.783 | -2.305 | 280 | 122 / 158 | 42 |
| DYN-AGE | 56.004 | 0.000 | 0 | 0 / 0 | 8 |
| DYN-LENGTH | 55.463 | -1.214 | 129 | 58 / 71 | 24 |
| SWAP-STATE | 54.777 | -2.248 | 297 | 129 / 168 | 42 |

DYN ferme 1 053 fois, SWAP 1 080, FIX2 1 456, FIX4 728. DYN et SWAP divergent sur 1 455/2 910 origines quant à fermeture, et FIX2/FIX4 respectivement 1 419/1 261. Les âges 0/1/2/3 occupent 1 053/1 053/537/267 origines. La grammaire modifie réellement sa frontière, même à H+1.

Pourtant FIX2-STATE, FIX4-STATE et DYN-AGE produisent exactement les décisions de LAST (56,004 %). L'état dynamique complet 54,783 % modifie 280 décisions, 122 réparations et 158 dommages, borne descriptive −2,305 pp. DYN-LENGTH 55,463 % (58/71) également sous LAST. SWAP-STATE 54,777 %, proche agrégat mais pas forcément mêmes décisions. Ce port confirme le résultat J+1 : la règle dynamique change la segmentation, pas d'amélioration directionnelle robuste. Éviter les retunes de cette grammaire sur ces lots. Aucun 60 % confirmé, aucune promotion, CUT non apparié. Données de recherche personnelle historiques, aucun prix, prévision par cas ou poids publié.
