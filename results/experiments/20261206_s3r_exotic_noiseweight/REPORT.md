# H1-130 · NOISEWEIGHT : privilégier les heures calmes à l’entraînement ne bat pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/7b10a2c44becac3bdf1c7699d33730f931773ae7/research/s3r_exotic/PROTOCOL_130_NOISEWEIGHT.md) · [Code](../../../research/s3r_exotic/noiseweight.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les 22 entrées CUT restent identiques. Seule la pondération à l'ajustement change, en fonction de la volatilité connue à l'origine. Pas de filtrage ni de pondération à l'évaluation.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| active | 55,5007 | 0.2456603 |
| half | 55,7293 | 0.2456929 |
| hour | 55,0115 | 0.2469129 |
| quiet | 55,6904 | 0.2457719 |
| ridge | 55,7143 | 0.2456420 |
| turned | 55,6807 | 0.2456712 |

L'inverse de volatilité entier cède 0,024 point à CUT (IC apparié 95 % [−0,157 ; +0,106] point), deux années gagnées sur cinq et aucun critère corrigé franchi. Le bras racine carrée est à +0,015 point au total, descriptif seulement ; son Brier est moins bon que celui de la référence. Les poids tournés dans chaque mois restent au même niveau que le bras principal. Rien n'est promu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.noiseweight --manifest input-manifest.json --out exotic130`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de poids uniformes, seuils et égalité avec CUT gelé, modèle constant, distribution mensuelle et futur. Deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
