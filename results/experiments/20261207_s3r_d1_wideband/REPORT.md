# D1-185 WIDEBAND — passer de 16 à 128 champs sans données nouvelles

[Protocole](../../../research/s3r_d1/PROTOCOL_185_WIDEBAND.md) · [Code](../../../research/s3r_d1/wideband_d1_185.py) · [Métriques](metrics.json)

Les mêmes 14 valeurs de TWIN sont lues par un banc sin/cos à 8 ou 64 directions fixes, one-thread CPU et régression fermée. Cet essai teste la largeur de la représentation, pas le temps d'entraînement d'un gros réseau. Le témoin répète huit fois les 16 colonnes compactes avec même norme : plus de coefficients nominaux sans information supplémentaire. 1 826 dates UTC Bitstamp 2017–21 ; même TWIN, même seuil et TRAIN causal.

| Variante | Champs ajoutés | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|---:|
| TWIN | 0 | 54,52 % | 0,247736 | 0 |
| Compact | 16 | 53,59 % | 0,247537 | 118 |
| Duplicata | 128 | 53,59 % | 0,247537 | 118 |
| Large | 128 | 53,62 % | 0,247439 | 98 |

Écart large −0,90 point contre TWIN (95 % apparié [−1,99 ; +0,14]) et +0,034 point brut contre compact (95 % [−1,16 ; +1,08]). Un gain descriptif de Brier de 0,120 % relatif contre TWIN ne se traduit pas en gain directionnel. Compact et duplicata identiques à 1e-12, décisions identiques. Ce n'est pas une preuve générale contre davantage de puissance ; cette forme précise n'est pas à promouvoir.

Tests de normalisation TRAIN, isolation des autres lignes TEST, même TWIN et double replay exact. Aucune réserve 2022–26 ni PnL. Rejouer avec données épinglées, TWIN38 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.wideband_d1_185 --out daily185`.
