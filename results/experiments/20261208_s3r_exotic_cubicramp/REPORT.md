# H1-517 CUBICRAMP
À quatre ratios identiques, changer la taille du réseau et la durée d'entraînement. [Protocole](PROTOCOL.md) gelé avant calcul (`4101157`), 43 800 origines, 43 056 ajustables, une graine appariée, mêmes plis et seuil.

| Décodeur | Poids | Pas | Exactitude équilibrée | Brier |
|---|---:|---:|---:|---:|
| Étroit et court | 20 | 5 | 55,708 % | 0,245641 |
| Étroit et long | 20 | 20 | 55,687 % | 0,245639 |
| Large et court | 80 | 5 | 55,681 % | 0,245635 |
| Large et long | 80 | 20 | 55,688 % | 0,245623 |
| Ridge, même token | 4 | direct | 55,613 % | 0,245592 |
| CUT | — | — | 55,714 % | 0,245642 |

Allonger l'apprentissage modifie 43 décisions pour 20 poids et 304 pour 80. Le bras large et long ne bat pas le plus petit et ne dépasse pas CUT (−0,026 point, IC mensuel 95 % [−0,112 ; +0,054]). Différence contre Ridge +0,075 point, IC [−0,003 ; +0,159], Brier moins bon que Ridge. Ce pilote écarte un gain établi pour cette matrice seulement, pas les architectures plus grandes en général. Pas de nouvelle validation indépendante ni d'accès à la réserve.

[Code](../../../research/token_grammar/cubicramp_h1.py), [métriques](metrics.json). Fixtures : apprentissage réel simulé, activation et labels hors TRAIN. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet. Temps CPU (user + system), deux exécutions : 34,728 s et 36,672 s (lecture et score inclus).
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.cubicramp_h1 exotic517/a
```
