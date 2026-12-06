# H1-125 · SPLINEGATE : plus de degrés de liberté, pas de gain

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/b027d96f6847d1e8cf4d150f9456f9e37e3cfaf9/research/s3r_exotic/PROTOCOL_125_SPLINEGATE.md) · [Code](../../../research/s3r_exotic/splinegate.py) · [Mesures](metrics.json) · [Temps par bras, cinq plis](timing.json).

Même cible H+1 et mêmes 43 800 origines BTC/USD Bitstamp 2017–21 ; mêmes données, fenêtres et seuils. Erratum du protocole : CUT-54 est le numéro du cycle de la référence, **pas** son nombre de champs. Le vecteur CUT effectivement publié est à 22 champs, reproduit bit à bit ; la règle de transformation par champ et les contrastes ont été appliqués tels quels.

| Variante | Coefficients, biais inclus | Précision équilibrée (%) | Brier | Temps cumulé Ridge (s) |
|---|---:|---:|---:|---:|
| lean | 45 | 55,5680 | 0.2456586 | 0.108 |
| replicated | 89 | 55,5975 | 0.2457325 | 0.288 |
| rich | 89 | 55,5980 | 0.2456846 | 0.274 |
| ridge | 23 | 55,7143 | 0.2456420 | 0.054 |

RICHE est sous CUT de 0,116 point (IC apparié 95 % [−0,256 ; +0,024] point), aucune année gagnée. L'écart avec la duplication linéaire de même largeur est de +0,0005 point ; aucun des trois critères corrigés n'est franchi. Le solveur à 89 coefficients a pris environ cinq fois le temps de base, hors construction commune des variables. Ce pilote ne généralise pas à tous les modèles non linéaires ; il écarte uniquement ce changement comme gain établi.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.splinegate --manifest input-manifest.json --out exotic125`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de quantiles et modification de la validation, comparatif bit à bit avec la référence privée CUT-54 ; deux exécutions identiques pour mesures et archive privée, chronométrage séparé non déterministe. Aucun prix ou prévision par date publié, réserve intacte, aucune action de trading.
