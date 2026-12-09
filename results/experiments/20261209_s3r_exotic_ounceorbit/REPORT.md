# H1-881 · OUNCEORBIT

Le token attend que les signes BTC/USDT et PAXG/USDT fassent un tour complet dans le même sens, sans sauter de quadrant. Il ferme **433 heures sur 8 666 appariées (5,0 %)**, change 45 décisions et donne **53,759 % contre 53,770 %** pour CUT sur ces mêmes heures. Écart −0,011 point, IC 95 % par blocs mois [−0,196 ; +0,138]. Sur toutes les heures, 55,712 % contre 55,714 % CUT.

| Variante | Émissions TRAIN | Émissions MONITOR | Direction sur 8 666 h |
|---|---:|---:|---:|
| Tour ordonné BTC–PAXG | 191 | 433 | 53,759 % |
| PAXG retardé d’une heure | 168 | 534 | 53,771 % |
| Quatre quadrants sans ordre | 1 252 | 3 165 | 53,748 % |
| BTC seul, signes courant et précédent | 1 257 | 4 218 | 53,539 % |
| CUT | — | — | 53,770 % |

Le tour synchronisé ne bat ni CUT ni l’or retardé. Le Brier nominal 0,248192 contre 0,248210 n’établit pas de gain de direction. PAXG est le proxy tokenisé, pas l’or physique ; les unités ne sont pas extrapolées avant le début des archives. Un premier exécutable contenait une coordonnée de durée non prévue ; sortie écartée sans consulter son score, puis deux répliques de la version à six champs prévus.

[Protocole](PROTOCOL.md) prépublié (`3cfb726bd94d6bfef499ae284fd1a2f1395c4627`), [code et fixtures](../../../research/token_grammar/ounceorbit_h1_881.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`45ef4235a9655e32997fd48b516d8d0d572e6a78dba4aa0f972dfed166d37f3a`) et des sorties privées (`0742ee204e68473a832d81067e6c9ff73a169e575928a9bc5df4b60c0e1226d8`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ounceorbit_h1_881 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
