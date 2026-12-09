# H1-884 · AFFINESEAM

**Pas de gain.** Lire une suite de bougies dans les deux sens peut inverser l'écart de composition, sans changement du signe cumulé des corps. Cette frontière arrive nettement plus souvent avec les bougies M1 (89,2 %, médiane 6 min) qu'avec les M5 (56,7 %, médiane 20 min), mais prédit moins bien que CUT.

| Variante | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| M1, frontière typée corps/mèches | 55,629 % | 55,649 % |
| M5, même frontière | 55,683 % | 55,655 % |
| M1, oubli constant sans typage par mèches | 55,673 % | 55,667 % |
| M1, coupe fixe à 30 min | 55,676 % | 55,729 % |
| CUT gelé | 55,714 % | 55,714 % |

Les 43 800 origines de référence ont toutes les bougies requises ; sans fermeture admissible, CUT décide. La coupe M1 principale change 594 décisions ; écart de précision équilibrée −0,065 point (IC 95 % par mois [−0,168 ; +0,049]), Brier 0,245657 contre 0,245642. Sur les 22 339 heures où **tous** les témoins ferment, le M1 long fait 55,594 %, contre 55,581 % en M5 long et 55,675 % pour CUT : couverture et résultat ne se confondent pas.

TRAIN : 17 524 à 35 044 heures admissibles en élargissant la période. Pour le M1 typé, 8 497 à 16 871 fermetures, mais ce quasi-doublement n'améliore que d'environ 0,020 point le score nominal M1. La coupe fixe longue est nominalement meilleure sur l'ensemble, pas sur l'intersection ; pas de nouveau repère. Ce test n'isole pas tous les effets de la résolution : les corps et mèches agrégés en M5 n'ont pas la distribution M1. Ce n'est pas une validation indépendante, ni un résultat de trading.

[Protocole avant exécution](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/affineseam_h1_884.py). Python 3.12.16, NumPy 2.3.5, BLAS mono-thread ; fixture d'ordre, invariance après fermeture et changement d'échelle ; deux relectures concordent à l'octet pour le JSON et les prédictions conservées en privé. Rejouer depuis la racine avec le manifeste et les entrées épinglées :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/affineseam_h1_884.py /tmp/trame-affineseam
```
