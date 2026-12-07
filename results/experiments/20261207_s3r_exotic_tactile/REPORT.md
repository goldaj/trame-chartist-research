# H1-263 TACTILE — quand une part du mouvement dépasse sa part du volume

[Protocole](../../../research/s3r_exotic/PROTOCOL_263_TACTILE.md) · [Code](../../../research/s3r_exotic/tactile_h1_263.py) · [Métriques](metrics.json)

Huit champs : par fenêtre de 15 minutes et par direction, différence entre la part du déplacement absolu et la part du volume total. La minute de clôture est déjà terminée, cohérente au point de base près avec l'archive horaire ; ce n'est pas une mesure causale d'impact. 43 800 origines Bitstamp H1/M1 2017–21 ; 43 056 ajustées.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| Volume aligné | 55,683 % | 0,245654 | 303 |
| Volume unitaire | 55,668 % | 0,245640 | 288 |
| Volume tourné de cinq minutes | 55,589 % | 0,245641 | 459 |

Écart −0,031 point contre CUT, intervalle 95 % apparié [−0,107 ; +0,044] point, 26 mois gagnés sur 59. Le volume tourné perd en BA brute, mais aucune borne corrigée positive ; les deux témoins ont un Brier légèrement meilleur. La grammaire modifie 0,693 % du poids équilibré. Ne pas élargir.

Tests parts opposées, unité, futur, trou et rejet de divergence H1. Double replay exact, réserves intactes et prédictions privées. Rejouer avec données épinglées, CUT54 et `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.tactile_h1_263 --manifest input-manifest.json --out exotic263`.
