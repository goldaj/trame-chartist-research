# D1-439 CUBICDAY
À token et cible inchangés, augmenter largeur et durée d'apprentissage du réseau. [Protocole](PROTOCOL.md) gelé avant calcul (`899ee6d`), 1 826 origines / 1 706 ajustables, une graine appariée, mêmes plis et seuil.

| Décodeur | Poids | Pas | Exactitude équilibrée | Brier |
|---|---:|---:|---:|---:|
| Étroit et court | 20 | 5 | 54,343 % | 0,247742 |
| Étroit et long | 20 | 60 | 54,181 % | 0,247790 |
| Large et court | 160 | 5 | 53,800 % | 0,247711 |
| Large et long | 160 | 60 | 53,826 % | 0,247897 |
| Ridge, même token | 4 | direct | 53,826 % | 0,247767 |
| TWIN | — | — | 54,521 % | 0,247736 |

24 décisions changent en prolongeant le petit réseau, 98 pour le grand. Le bras large et long est à −0,695 point de TWIN (IC mensuel 95 % [−1,804 ; +0,558]) et à +0,00018 point de Ridge malgré des prédictions différentes. L'allongement n'apporte pas de gain directionnel établi dans cette configuration. Une seule architecture et une graine : ce n'est pas une conclusion contre les modèles plus grands en général. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/cubicday_d1.py) et [métriques](metrics.json), deux exécutions CPU déterministes (8,175 s et 8,490 s utilisateur+système ; lecture et métriques incluses). Fixtures d'apprentissage, d'activation, de causalité et de label hors TRAIN.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.cubicday_d1 daily439/a
```
