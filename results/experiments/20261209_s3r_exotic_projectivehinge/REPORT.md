# H1-888 · PROJECTIVEHINGE

**+0,043 point nominal, pas de nouveau repère.** Quatre clôtures records successives forment deux birapports : l’un sur les espacements des records en temps, l’autre sur les écarts de leurs niveaux en log-prix. Le fragment se ferme au premier renversement du signe de la différence, côté hausse ou baisse. Un cadre dans lequel les prix progressent de façon affine dans le temps ne produit aucun écart.

| Variante | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| Renversement M1 | 37 008 | 55,690 % | 55,757 % |
| Renversement M5 | 6 476 | 55,667 % | 55,657 % |
| Horloge en rangs de records (M1) | 36 989 | 55,666 % | 55,706 % |
| Premier écart au lieu du renversement (M1) | 42 370 | 55,612 % | 55,639 % |
| CUT gelé | repli, 43 800 origines | 55,714 % | 55,714 % |

Sur toutes les origines, M1 long change 415 décisions ; IC 95 % par mois du delta contre CUT [−0,044 ; +0,130] point, Brier 0,245638 contre 0,245642. L’horloge physique donne +0,051 point par rapport aux rangs (IC [−0,008 ; +0,107]). Le témoin premier écart est derrière de 0,118 point sans correction ([+0,012 ; +0,213]), mais la borne corrigée est légèrement négative. Sur ses propres 37 008 fermetures, M1 long fait 55,847 % contre CUT 55,796 %. Sur les 6 015 fermetures les deux résolutions, M1 fait 55,747 %, M5 55,410 % et CUT 55,889 % ; la résolution ne suffit pas à isoler un gain. La médiane M1 est 11 min, contre 30 pour M5. La couverture change avec le nombre d’occasions de constituer un quartet.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/projectivehinge_h1_888.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques à l’octet ; vérifications de la bascule synthétique, de la reparamétrisation affine et du suffixe. Réserve 2022–26 fermée. Commande depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/projectivehinge_h1_888.py /tmp/trame-projectivehinge
```
