# H1-127 · SHADOWMASS : pondérer les mèches par volume n’améliore pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/90c5c853d0b7e344a8012c065b9a199fd354d8cb/research/s3r_exotic/PROTOCOL_127_SHADOWMASS.md) · [Code](../../../research/s3r_exotic/shadowmass.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Les 60 minutes OHLCV sont disponibles et alignées sur 43800 origines ; aucune origine retirée. Les rapports distinguent asymétrie et masse totale des mèches, sans interférence de l'unité absolue du prix/volume.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| hour | 55,0115 | 0.2469129 |
| reverse | 55,6869 | 0.2456478 |
| shadowmass | 55,6804 | 0.2456358 |
| small | 55,6526 | 0.2456443 |
| unit | 55,6888 | 0.2456425 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,034 point à CUT (IC apparié 95 % [-0,155 ; 0,080], points). Deux années gagnées sur chacun des témoins, dont les deux variantes sans alignement du volume, légèrement meilleures au total. Attribution rejetée selon le critère préfixé ; aucun modèle promu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.shadowmass --manifest input-manifest.json --out exotic127`. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles de géométrie valide, pondération, invariances prix/volume et futur ; deux répétitions identiques octet pour octet pour métriques et archive privée. Agrégats uniquement. Réserves intactes et aucune action de trading.
