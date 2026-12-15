# H+1 : apprendre chaque heure aide un peu ; le contexte récent fait l’essentiel

Prévision de l’amplitude suivante, 17 520 heures par lot Bitstamp. À chaque heure, la prévision lit le même contexte des trois heures passées ; seule la cadence de mise à jour des compteurs roulants change.

| Brier ordonné marginal (plus bas = mieux) | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence simple (mise à jour horaire) | 0,17810 | 0,19531 |
| Contexte, compteurs relus chaque semaine | 0,17131 | 0,19231 |
| Contexte, compteurs relus chaque jour | 0,16977 | 0,19144 |
| Contexte, compteurs relus à chaque clôture | **0,16937** | **0,19121** |

L’actualisation horaire bat la quotidienne de **0,24 %** et **0,12 %** en relatif. Écarts absolus et IC 95 % par mois : 0,000400 [+0,000213 ; +0,000665] et 0,000228 [+0,000141 ; +0,000334]. La log-loss va dans le même sens. À cadence quotidienne égale, le contexte réduit la perte de **4,84 % et 2,10 %** contre **4,90 % et 2,10 %** à cadence horaire. L’essentiel provient donc du contexte d’amplitude, non de l’ajustement des compteurs à chaque réponse. Ces chiffres n’évaluent ni l’amplitude quotidienne ni la direction ; les décisions CUT sont inchangées. Examen exploratoire, réserve 2022–26 fermée.

Rejouer au même emplacement que le pilote marginal : `flock -n ../exotic-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py`. Le script vérifie les empreintes des mêmes entrées et les frontières temporelles. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
