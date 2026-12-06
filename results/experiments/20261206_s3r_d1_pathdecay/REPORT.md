# D1-46 · PATHDECAY : l'effet court n'est pas le même qu'en H1

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/8d368be8579a67768b9cbbb4bc19f3c839141a99/research/s3r_d1/PROTOCOL_46_PATHDECAY_D1.md) · [Mesures](metrics.json) · [Code](../../../research/s3r_d1/pathdecay.py).

Sur 1 826 jours 2017–21, les **mêmes** prévisions TWIN et censurées de trois heures sont confrontées à cinq horizons de diagnostic. Rien n'est entraîné ou promu. La cible officielle reste +24 h depuis la clôture réelle.

| Horizon (h) | TWIN depuis le close (%) | Censuré depuis le close (%) | Écart depuis le close (points) | Écart depuis la médiane des 3 dernières heures (points) |
|---:|---:|---:|---:|---:|
| 1 | 54,89 | 51,53 | 3,36 | -2,36 |
| 3 | 54,05 | 50,62 | 3,43 | -2,02 |
| 6 | 54,15 | 50,62 | 3,53 | -0,36 |
| 12 | 54,57 | 51,42 | 3,15 | 0,72 |
| 24 | 54,52 | 51,17 | 3,35 | 1,16 |

Depuis le vrai close, +24 h moins +3 h : −0,09 point, IC corrigé [−2,79 ; +2,85], pas de décroissance démontrée. Depuis la médiane : +3,18 points [0,31 ; 5,99], le désavantage initial de TWIN s'inverse. Cela établit une sensibilité à la marque dans ce diagnostic, pas la cause du signal ni un résultat de trading. Contrairement à H1, l'écart depuis la vraie clôture reste proche de 3,3 points à tous ces horizons.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.pathdecay --out daily46`. Dépendances locales : deux archives privées vérifiées D1-38/39, agrégats D1-44 et série H1 épinglée. Python 3.12.16, NumPy 2.3.5, CPU. Contrôles horaires, trous, invariance de la marque au futur, égalité canonique D1-44 ; deux exécutions, JSON identique octet pour octet. Aucun prix ni prévision par date publié, aucune réserve ouverte.
