# H1-510 GATEWICKS
La plage des 8 premières bougies sert de frontière pour les 8 suivantes ; le token encode quel côté cède et éventuellement quand l'autre cède. Si les deux côtés sont touchés dans la première heure, aucune conjecture sur l'ordre interne. [Protocole](PROTOCOL.md) gelé avant calcul (`7913c11`). 43 800 origines, 43 056 ajustables. Les hauts/bas observent 34 171 premiers franchissements contre 26 614 avec clôtures seules ; 368 sont ambigus, et 4 036 traversées ont un ordre observable contre 1 137 via clôtures seules. L'inversion de séquence change 24 569 mots (57,06 %).

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Franchissements par hauts/bas | 55,627 % | 0,245622 |
| Ordre inversé | 55,645 % | 0,245624 |
| Ordre des clôtures seules | 55,637 % | 0,245617 |
| Marges seules | 55,655 % | 0,245617 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,088 point, IC mensuel 95 % [−0,182 ; +0,011]. La meilleure observabilité des traversées n'améliore pas la direction dans cet essai. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/gatewicks_h1.py), [métriques](metrics.json). Fixtures haut→bas, bas→haut, ambiguïté et invariance au futur. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.gatewicks_h1 exotic510/a
```
