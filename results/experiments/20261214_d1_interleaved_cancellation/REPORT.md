# J+1 · Les annulations entrelacées ne se transfèrent pas

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | Jours | TWIN | Croisement strict | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|---:|
| 2017–19 | 2020 | 366 | 56,696 % | 56,193 % | 11 / 12 | −2,230 pts |
| 2017–19 | 2021 | 364 | 55,838 % | 54,775 % | 8 / 12 | −2,285 pts |
| 2020 | 2021 | 364 | 55,838 % | 54,213 % | 4 / 10 | −3,514 pts |

À fit long, **80 émissions** chaque année, mais 23 puis 20 décisions changées. Le signe brut sur les mêmes fronts fait 56,843 % en 2020 (+0,147 pt ; borne −2,729) et 53,908 % l’année suivante. Le témoin à classes tournées fait mieux que le candidat en 2020 comme en 2021, tandis que le témoin sans condition gagne seulement +0,048 point en 2021 (22 réparées / 22 ajoutées, borne −2,883 pts). Brier du candidat moins bon sur les trois comparaisons. Une frontière non équivalente ne suffit pas à isoler les bonnes corrections. Pas de réglage sur le lot.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Fenêtres complètes et garde de huit heures, pas d’accès à la réserve ni de prévisions par cas publiées.