# H1-898 · SWAPORIENTATION

**Résister à toutes les transpositions adjacentes change la coupure, pas la qualité de prédiction.** La somme de déterminants décrit une orientation locale du couple corps/mèches. Le mot ferme au premier passage où chacun des échanges d’une paire adjacente préserve ce signe, alors qu’au tic précédent le signe était le même mais pas encore robuste. Le calcul incrémental a été contrôlé contre l’énumération des échanges.

| Variante | Fermetures 2017–21 | Âge médian | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|---:|
| M1, toutes les paires | 22 761 | 13 min | 55,719 % | 55,702 % |
| M5, toutes les paires | 4 045 | 25 min | 55,690 % | 55,703 % |
| M1, dernière paire seulement | 41 224 | 7 min | 55,690 % | 55,676 % |
| M1, premier signe non nul | 43 343 | 5 min | 55,646 % | 55,674 % |
| CUT gelé | repli, 43 800 origines | — | 55,714 % | 55,714 % |

M1 long change 59 décisions, delta −0,012 point (IC95 % par mois [−0,042 ; +0,022]), Brier pratiquement identique. Sur les 2 017 fermetures communes M1/M5, 54,739 % et 54,453 %, contre CUT 54,597 % : écart M1 de signe différent de l’ensemble, non établi. Le TRAIN long double les fermetures M1 (3 122 à 6 502), mais n’améliore pas le score nominal du TRAIN court. La robustesse porte uniquement sur une seule permutation adjacente de la représentation, pas sur l’orientation du prix futur.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/swaporientation_h1_898.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de la bascule au cinquième tic, d’énumération exhaustive des permutations locales et de suffixe. Données individuelles privées et réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/swaporientation_h1_898.py /tmp/trame-swaporientation
```
