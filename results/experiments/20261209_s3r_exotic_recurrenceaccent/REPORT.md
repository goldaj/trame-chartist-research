# H1-789 · RECURRENCEACCENT

Un trio de clôtures proches mais espacées de dix minutes ou plus est présent dans **92,97 %** des fenêtres ajustées (cinq trios en médiane). Le candidat mesure l'accent de volume au milieu de ces retours, par rapport aux deux bords. Il modifie 1 184 directions face au volume déphasé et 1 038 face aux paires seules, mais ne dépasse pas CUT.

| Variante | Exactitude équilibrée sur 43 800 origines | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Accent au deuxième retour | 55,695 % | 771 / 779 |
| Graphe et marges | 55,633 % | 624 / 660 |
| Relations par paires | 55,587 % | 700 / 756 |
| Volume déphasé | 55,575 % | 798 / 860 |

Écart brut +0,108 point contre les paires et +0,120 contre le volume déphasé ; aucune borne corrigée positive. Écart −0,019 point à CUT (IC apparié mensuel [−0,228 ; +0,184]). Brier 0,245477 vs CUT 0,245642 ; les marges seules font mieux, 0,245403. Le motif reste une piste exploratoire, pas une amélioration établie.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/recurrenceaccent_h1.py) · [Métriques et empreintes](metrics.json), archive M1 épinglée. Deux relectures CPU identiques (13,93/14,19 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.recurrenceaccent_h1 exotic789/a`, puis `b`. Triangles, rotation et invariance au futur vérifiés ; réserve fermée.
