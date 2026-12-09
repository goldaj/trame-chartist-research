# H1-818 · RANGECROWD : trois plages se recouvrent, aucune n'en englobe une autre

La troisième plage ferme une clause à sa clôture si elle termine un triplet à noyau commun, sans qu’aucune des trois bougies contienne une autre. Le critère sépare trois plages qui se décalent tout en restant liées, trois plages emboîtées, et trois plages disjointes. Un triplet passé n'est jamais redécoupé. Cette règle demande une **intersection présente** et des inclusions impossibles, à la différence de RANGEBRACKET qui ferme à la perte d’intersection.

| Bras, même MONITOR | Heures avec coupe | Coupe médiane | Direction H+1 équilibrée, TRAIN long |
|---|---:|---:|---:|
| CUT | — | — | 55,714 % |
| Triplet strict, 1 min | 95,87 % | 6 min | 55,631 % |
| Triplet strict, 5 min | 97,84 % | 20 min | 55,676 % |
| 1 min, intersection non obligatoire | 99,98 % | 4 min | 55,703 % |
| 1 min, inclusion permise | 99,48 % | 4 min | 55,663 % |

Le noyau représente typiquement **13,93 %** de l’enveloppe pour les clauses closes à 1 min. Sur 43 800 origines, la version minute stricte change 367 décisions, mais reste à **−0,084 point contre CUT** (IC mensuel [−0,170 ; +0,003]). Elle atteint 55,653 % avec TRAIN 2015–16 (17 417 heures) contre 55,631 % avec TRAIN 2013–16 (34 810 heures). L’écart long−court de −0,023 point (IC [−0,058 ; +0,011]) ne montre pas de bénéfice à remonter plus loin pour cette grammaire.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/rangecrowd_h1_818.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rangecrowd_h1_818.py exotic818/a`. Or minute non disponible sur la période complète ; aucune valeur 2022–26 ni aucun ordre.
