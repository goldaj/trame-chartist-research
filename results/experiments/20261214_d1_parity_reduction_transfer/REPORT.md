# Quatre mouvements H4 approchent 60 % en 2020, puis passent sous TWIN

| Bras | TRAIN 2017–19 → 2020 | TRAIN 2017–19 → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| TWIN | 56,696 % | 55,838 % | 55,838 % |
| Parités strictement paires, aire | 57,020 % | 55,008 % | 54,374 % |
| Même front strict, déplacement net | 54,778 % | 54,434 % | 57,231 % |
| Parité simple | 58,200 % | 54,201 % | 51,894 % |
| Quatre mouvements | **59,232 %** | **54,201 %** | 54,105 % |

Comparaisons à mêmes 366 jours en 2020 et 364 en 2021 ; origines avec six blocs complets : 365 et 361. TRAIN long 1 088, TRAIN court 364. Le témoin à quatre mouvements gagne +2,536 points en 2020 (15 réparations / 5 dégradations ; borne basse du delta +0,154 pt), **mais perd 1,637 point en 2021 sans réajustement** (6/12, borne −3,289). L’aire à front strict est sous TWIN en 2021. Le déplacement net au même front est le meilleur du pli court, mais sa borne −2,293 et sa baisse au pli long ne permettent pas de le promouvoir non plus. Le résultat de 2020 n’atteint pas 60 % et n’est pas transférable.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Inputs et origines pré-2022 vérifiés. Aucune réserve ni valeurs de marché publiées.