# D1-191 COUNTERLEG — le désaccord réel ou apparent de la deuxième jambe

[Protocole](../../../research/s3r_d1/PROTOCOL_191_COUNTERLEG.md) · [Code](../../../research/s3r_d1/counterleg_d1_191.py) · [Métriques](metrics.json)

Dans quatre tranches de six heures terminées, pondérer le mouvement BTC/USD par sa part directionnelle si ETH/USD implicite le contredit. ETH/USD est **calculé** avec ETH/BTC Binance × BTC/USD Bitstamp, pas directement coté ; tampon d'une heure et dates exactes. Sur 1 826 dates UTC Bitstamp 2017–21, 718 admissibles et 603 ajustées après minimum TRAIN.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Opposition en USD implicite | 54,470 % | 0,247727 | 3 |
| Opposition à ETH/BTC directement | 54,266 % | 0,247902 | 41 |
| Jambe ETH/BTC reculée d'une heure | 54,521 % | 0,247760 | 2 |

Écart −0,051 point contre TWIN, intervalle 95 % apparié [−0,246 ; +0,126] point et 1 mois gagné sur 20. Sur seulement trois décisions changées (0,169 % du poids équilibré), aucun gain établi et aucune voie vers 70 % par cette seule surcouche. Ce test n'invalide ni ne confirme CROSSTALK D1-167, qui utilisait un autre mécanisme.

Fixtures du changement de dénominateur, de l'échelle, du futur et d'un point manquant ; deux replays identiques et prédictions privées. Aucune réserve ni PnL. Rejouer avec données épinglées, TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.counterleg_d1_191 --private ethphase_sources --out daily191`.
