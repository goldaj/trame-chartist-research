# H1-128 · REVISIT : la fraîcheur des passages ne bat pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/5c30fa92e45be1c86c0f7a64990e07023f292df9/research/s3r_exotic/PROTOCOL_128_REVISIT.md) · [Code](../../../research/s3r_exotic/revisit.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les fenêtres remontent à 48 et 168 heures à horloge exacte ; 43800 origines ont leurs deux fenêtres valides. Aucune origine retirée.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| fraction | 55,5290 | 0.2455112 |
| hour | 55,0115 | 0.2469129 |
| perm | 55,6065 | 0.2454305 |
| revisit | 55,6073 | 0.2454392 |
| small | 55,6298 | 0.2455123 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,107 point à CUT (IC apparié 95 % [-0,311 ; 0,100], points). Le chronologique bat les fractions seules sur cinq années, mais ne se distingue pas du mélange et ne dépasse CUT qu'une seule année. La récence n'est pas isolée comme amélioration et aucun modèle n'est promu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.revisit --manifest input-manifest.json --out exotic128`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles d'âge, fractions invariantes à l'ordre, heure manquante, unité et futur ; deux répétitions identiques octet pour octet pour métriques et archive privée. Agrégats uniquement. Réserves intactes et aucune action de trading.
