# H1-129 · DRIFTGRID : la droite de tendance n’améliore pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/5300fcb76457b931148cbb3f1b0b63a2546bf711/research/s3r_exotic/PROTOCOL_129_DRIFTGRID.md) · [Code](../../../research/s3r_exotic/driftgrid.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les fenêtres complètes 4/24/120 heures sont disponibles sur 43800 origines ; aucune origine retirée. Pente et écart à la droite n'utilisent que les prix disponibles au moment de la clôture.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| driftgrid | 55,5049 | 0.2455010 |
| endpoint | 55,5701 | 0.2455236 |
| hour | 55,0115 | 0.2469129 |
| perm | 55,4623 | 0.2455105 |
| small | 55,6302 | 0.2455260 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,209 point à CUT (IC apparié 95 % [-0,376 ; -0,040], points). Le témoin sans ajustement fait un peu mieux ; la version 24 heures aussi, mais reste sous la référence. Une seule année gagnée contre CUT, aucune promotion selon les critères préfixés.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.driftgrid --manifest input-manifest.json --out exotic129`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de droite et de plat, permutation des incréments (retour net conservé), heure manquante, unité et futur. Deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
