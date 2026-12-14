# J+1 · Voter sur les rangs ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | TWIN | Premier cycle | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 366 j | 56,696 % | 56,460 % | 0 / 1 | −0,704 pt |
| 2017–19 | 2021, 364 j | 55,838 % | 55,277 % | 1 / 3 | −1,383 pt |
| 2020 | 2021, 364 j | 55,838 % | 55,570 % | 4 / 5 | −1,779 pt |

Le cycle ferme sur **28 / 44** fenêtres, dont les sorties diffèrent du dernier vote au même front 12 / 15 fois. Lire seulement le sac terminal donne **19 / 31** émissions sans changement de décision en fit long. Le Brier légèrement meilleur du cycle dans ces plis n’améliore pas la direction. La règle sans exiger cycle fait 54,334 % en 2020 et 52,247 % en 2021 sur fit long. Les deux horizons ont donc une différence de représentation mais aucun gain transféré. Pas de modification a posteriori.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée ; réserve fermée.