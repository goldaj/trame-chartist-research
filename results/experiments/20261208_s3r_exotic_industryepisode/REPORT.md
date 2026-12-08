# H1-609 · INDUSTRYEPISODE

Audit sans fit des 3 168 heures et 44 annonces du [pilote H1-607](../20261208_s3r_exotic_industrypulse/REPORT.md). Les fenêtres de trois fois 24 heures sont fixées à l’avance et comptent chacune 1 056 origines. L’annonce de départ reste la même dans les trois.

| Âge depuis première heure admissible | Croisement vs CUT (points BA) | Réparées / dégradées |
|---|---:|---:|
| 0–23 h | −0,127 | 24 / 25 |
| 24–47 h | −0,282 | 18 / 21 |
| 48–71 h | +1,353 | 36 / 22 |

Le croisement vs additif modifie neuf décisions, réparties sur sept annonces : huit réparations contre une dégradation. Le gain de +0,219 point nominal reste de +0,161 à +0,225 quand on retire une annonce à la fois, et vaut +0,260 hors 2020. Face à CUT : 78 réparations, 68 dégradations ; l’année 2021 est négative et les deux premiers jours ne contribuent pas positivement. La différence face au titre seul change de signe au retrait d’une annonce. Un retrait ne réentraîne rien et la dépendance temporelle des heures persiste ; ce constat **ne valide pas une fenêtre optimisée de troisième jour**.

Deux audits identiques et alignement exact avec CUT, `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.industryepisode_h1` après replay H1-607. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/industryepisode_h1.py)
