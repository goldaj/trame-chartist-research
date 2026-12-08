# H1-515 NEGATIONCLOSE
Un corps contraire est provisoire jusqu'à un second corps contraire ou l'accord de la mèche nette. L'heure de fermeture n'est pas antidatée. [Protocole](PROTOCOL.md) gelé avant calcul (`7706238`), 43 800 origines, 43 056 ajustables. 9 870 fragments restent provisoires à l'origine (22,92 %), 4,60 fermetures moyennes contre 4,93 avec la mèche retardée, 2,52 avec la confirmation fixe et 8,09 avec l'immédiate. 39 637 mots différents du témoin retardé (92,06 %). Le retard modifie les supports de fermeture, donc il n'est pas apparié en durée.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Confirmation corps ou mèche | 55,589 % | 0,245573 |
| Mèche retardée | 55,599 % | 0,245577 |
| Deux corps obligatoires | 55,613 % | 0,245555 |
| Confirmation immédiate | 55,595 % | 0,245569 |
| Marges seules | 55,598 % | 0,245571 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,125 point, IC mensuel 95 % [−0,279 ; +0,035] ; aucun avantage établi sur les témoins. Meilleure structuration de la fermeture ≠ meilleur signal directionnel. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/negationclose_h1.py), [métriques](metrics.json). Fixtures : confirmation, annulation et cas provisoire, mutation d'un suffixe inaccessible. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.negationclose_h1 exotic515/a
```
