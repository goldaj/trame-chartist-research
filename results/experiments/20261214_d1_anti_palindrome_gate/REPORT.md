# J+1 · Le mot miroir coupe souvent, sans améliorer TWIN

[Protocole](PROTOCOL.md) · [Formule](FORMULA.md) · [Code](check.py) · [Agrégats](metrics.json). Première opposition de moitiés réfléchies sur blocs de deux heures. 161/366 et 177/364 jours émettent, dont 150 précoces dans chaque année. L’arm miroir se distingue bien du net (141 et 155 orientations opposées) : cette distinction ne se transforme pas en prévision.

| TRAIN 2017–19 | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Miroir | 52,711 % | 53,676 % |
| Amplitude non signée | 55,869 % | 54,213 % |
| Signe net | 55,455 % | 54,153 % |
| Dernier signe | 53,302 % | 53,579 % |
| Durée seulement | 55,957 % | 53,921 % |

Miroir : 13 réparations/25 dommages puis 16/24. Borne à 95 % −6,213 et −4,372 points. TRAIN proche seul aggrave le miroir en 2021 (51,918 %). Ne pas promouvoir. Fixture de minuit UTC et conservation du préfixe réussies. Rejeu : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1_BITSTAMP TWIN_NPZ`. Aucun prix, prédiction individuelle ou accès à la réserve.
