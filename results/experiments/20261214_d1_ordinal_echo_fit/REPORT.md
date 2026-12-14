# J+1 · Un témoin proche de 60 % en 2020 échoue en 2021

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | Jours | TWIN | Écho | Dernier triplet | Somme | Écho par carré signé | Borne basse somme − TWIN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| long (461 émissions) | 2020 | 366 | 56.696 % | 57.933 % | 55.691 % | 59.379 % | 54.953 % | 0.168 pt |
| long (461 émissions) | 2021 | 364 | 55.838 % | 53.615 % | 51.978 % | 54.153 % | 52.235 % | -3.263 pt |
| near (140 émissions) | 2021 | 364 | 55.838 % | 55.144 % | 56.841 % | 55.277 % | 54.887 % | -4.396 pt |

Avec l’ajustement long, le **témoin somme** (pas l’écho) corrige 18 directions et en dégrade 7 en 2020 ; il marque 59,379 % et améliore le Brier de 0,242934 à 0,241824. En 2021, sans rien modifier, il corrige six directions et en dégrade douze, score 54,153 %. L’ajustement récent n’apporte pas de réplication. La borne positive en 2020 concerne le contraste à TWIN, pas un plancher de précision de 60 %. L’écho lui-même perd en 2021 avec les deux durées d'entraînement.

141 puis 151 émissions à la même frontière dans les bras, six puis treize polarités changées par le carré signé. Le précontrôle de minuit UTC a réussi sur les trois dates marqueurs, y compris les deux dates de changement d’heure testées. La dernière origine dont la cible passe en 2022 est exclue. Conclure que la saison d’amélioration ne se transfère pas ; ne pas la sélectionner rétroactivement et ne pas ouvrir la réserve. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES TWIN.npz`. Aucun prix ou cas unitaire publié.
