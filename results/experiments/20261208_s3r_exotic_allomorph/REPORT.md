# H1-531 ALLOMORPH

Tester si les mêmes ratios gardent leur sens entre fenêtres calmes et d'amplitude croissante. L'expansion couvre 46,52 % des 41 640 fenêtres ajustables. Les quatre ratios appris seulement en régime calme changent 554 décisions par rapport à la version à normalisation par l'amplitude de départ.

| Bras | Agrégé | Calme, ajustable | Expansion, ajustable | Brier agrégé |
|---|---:|---:|---:|---:|
| Ratios, apprend en calme | 55,649 % | 55,483 % | 56,232 % | 0,245518 |
| Ratios, apprend en expansion | 55,603 % | 55,442 % | 56,176 % | 0,245532 |
| Ratios, apprend sur les deux | 55,625 % | 55,490 % | 56,169 % | 0,245518 |
| Normalisation par échelle de départ | 55,561 % | 55,411 % | 56,115 % | 0,245516 |
| CUT | 55,714 % | 55,444 % | 56,423 % | 0,245642 |

Écart primaire−CUT −0,065 point, IC95 apparié par mois [−0,257 ; +0,121] ; primaire−autre normalisation +0,088 [−0,003 ; +0,177]. Les sous-scores ne sont que descriptifs, et CUT reste devant dans le régime visé par le transfert. Pas de preuve qu'une règle apprise sur une surface se transfère mieux que ce repère.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/allomorph_h1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/allomorph_h1.py exotic531/a` ; répéter avec `exotic531/b` et comparer les fichiers.
