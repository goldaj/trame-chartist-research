# H1-123 · OCCUPANCY : la durée des séjours n’améliore pas CUT

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/11aaff1f5f13b789d6e4e86dfbe0fc67c74f3250/research/s3r_exotic/PROTOCOL_123_OCCUPANCY.md) · [Code](../../../research/s3r_exotic/occupancy.py) · [Mesures](metrics.json).

Sur 43 800 origines, 2017–21, la cible reste le signe à la prochaine clôture H1 Bitstamp BTC/USD. Même cohorte, même historique, même Ridge et même seuil TRAIN que CUT. La grammaire teste la durée des excursions dans les quartiles extérieurs sur 5/10/20 clôtures, sans regarder après l'origine.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| constant | 50,0000 | 0.2498756 |
| cut | 55,7143 | 0.2456420 |
| fraction | 55,7143 | 0.2456420 |
| hour | 55,0115 | 0.2469129 |
| occupancy | 55,6530 | 0.2456436 |
| perm | 55,6622 | 0.2456398 |
| small | 55,6643 | 0.2456426 |
| whole | 55,5427 | 0.2455992 |

L'ajout complet cède 0,061 point à CUT (IC apparié 95 % [-0,098 ; -0,025], points). Aucun gain annuel sur CUT, trois gains sur cinq vs permutation ; le critère préfixé ne passe pas. Les fractions seules ne changent pas le score affiché ; hormis les ex æquo en bord de quartile, soustraire les deux fractions fournit mécaniquement zéro. Le contraste d'ordre est porté par les longueurs de séjour. Rien n'est promu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.occupancy --manifest input-manifest.json --out exotic123` (manifeste local au format transmis à `validate_minute_sources`). Python 3.12.16 et NumPy 2.3.5, CPU. Contrôles de permutation, chemins synthétiques et invariance au futur et à un changement d'unité. Deux exécutions identiques octet pour octet pour métriques et archive privée. Agrégats uniquement. Réserves intactes ; aucune conclusion de rentabilité.
