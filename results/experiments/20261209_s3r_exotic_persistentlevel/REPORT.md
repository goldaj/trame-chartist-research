# H1-779 · PERSISTENTLEVEL

Une première moitié déjà close choisit un niveau par durée de touches ; la deuxième moitié décrit ses clôtures, traversées et mèches relativement à ce repère. La persistance choisit un niveau différent du comptage simple dans 21,19 % des 43 056 fenêtres ajustées, et différent du passé réordonné dans 22,77 %. Ce dernier témoin change 573 directions par rapport au candidat, mais finit pratiquement au même score.

| Variante | Exactitude équilibrée sur 43 800 origines | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Plus longue séquence de touches | 55,559 % | 1 193 / 1 263 |
| Même règle sur passé réordonné | 55,559 % | 1 236 / 1 305 |
| Fréquence totale seule | 55,444 % | 1 196 / 1 316 |
| Médiane des clôtures anciennes | 55,539 % | 1 190 / 1 268 |
| Marges seules | 55,563 % | 823 / 890 |

Gain brut de +0,116 point contre le comptage, mais borne corrigée −0,019. Écart −0,155 point contre CUT (IC apparié mensuel 95 % [−0,384 ; +0,086]). Brier 0,245653 contre 0,245642 CUT. Le niveau persistant diffère bien du niveau le plus fréquent, mais ce test ne montre pas que l'ordre apporte une meilleure prévision.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/persistentlevel_h1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (1,50 et 1,22 s), test de collision des histogrammes, invariance à l'échelle et au futur. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.persistentlevel_h1 exotic779/a`, puis `b`. Prédictions individuelles privées et réserve fermée.
