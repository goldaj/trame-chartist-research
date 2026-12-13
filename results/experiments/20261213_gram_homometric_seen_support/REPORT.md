# GRAM : pouvoir distinguer deux formes ne suffit pas à apprendre leur différence

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/` et lancer dans ce répertoire avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1` : `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Seuls les timestamps de référence sont consultés, pas ses prédictions ni ses labels.

| Année | Jours théoriquement ambigus | Signatures distinctes ces jours-là | Avec ≥1 occurrence passée de chaque état | Avec ≥4 occurrences passées de chaque état |
|---|---:|---:|---:|---:|
| 2017 (pas d’antériorité dans ce test) | 69 | 48 | 0 | 0 |
| 2018 | 64 | 56 | 4 | 0 |
| 2019 | 63 | 47 | 10 | 0 |
| 2020 | 59 | 44 | 22 | 0 |
| 2021 | 63 | 48 | 19 | 0 |

Binariser le triplet (présent/absent) ramène les cas théoriques à **318** au lieu des **449** du [compteur entier](../20261213_d1_homometric_coverage/REPORT.md). En 2018–21, seuls 55 jours sur 1 461 (3,76 %) retrouvent même un exemple antérieur de chaque état sous la même signature de paires ; aucun ne passe le minimum fixé. Un décodeur conditionnel par signature n’est donc pas testable avec ce minimum sur ce lot. Ce n’est pas un échec éventuel d’un modèle mutualisant les signatures proches ; celui-ci devrait expliciter quels motifs il fusionne, puis contrôler que le gain ne vient pas d’un élargissement de la portée sans information nouvelle. Aucun résultat de direction.
