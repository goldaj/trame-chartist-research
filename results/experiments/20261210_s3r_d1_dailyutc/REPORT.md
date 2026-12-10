# J+1 · Les quatre derniers modèles ont été rejoués aux vraies clôtures UTC
Seule l'horloge des entrées change. Les 1 826 dates, étiquettes, seuils et prédictions de référence sont strictement identiques.

| Modèle principal | Horloge originale | Horloge UTC exacte | Décisions changées |
|---|---:|---:|---:|
| RANKTEAR | 52,241 % | 53,224 % | 168 |
| TWOPARSE | 54,521 % | 54,521 % | 0 |
| TWOPARSE-OPEN | 53,979 % | 51,851 % | 137 |
| HULLGATE | 53,885 % | 53,911 % | 94 |

TWOPARSE reprend TWIN sans modifier une décision. Même le témoin « une seule lecture », auparavant à 55,063–55,114 %, retombe à 54,351–54,503 % après correction. Aucun résultat principal ne dépasse TWIN (54,521 %). Le rejeu [D1-871](../20261210_s3r_d1_latticeutc/REPORT.md) et le [contrôle triangle–polygone](../20261210_valid_daily_clock_sweep/REPORT.md) couvrent les deux autres cycles de l'erratum D1-864…869.

Le protocole de rejeu a précédé l'entraînement. Deux répétitions identiques, labels et données avant 2022 seulement. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/dailyutc_d1_872.py /tmp/dailyutc872` après production locale des sorties initiales, dont les archives individuelles ne sont jamais publiées.
