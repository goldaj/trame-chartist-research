# H1-895 · MUTESWAP

**Une bougie plate avec des échanges n’est pas un silence de marché.** Le découpage ferme quand deux triplets ont les mêmes signes directionnels (plus puis moins, ou l’inverse) et surtout des pauses centrales de natures opposées : soit un créneau présent sans aucun échange, soit une bougie négociée à corps plat. Un timestamp absent n’est jamais converti en pause. Le token conserve ce changement de type et les proportions de forme/volume des bougies directionnelles.

| Variante | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, pauses échangées | 201 | 55,707 % | 55,700 % |
| M5, même définition | 0 | pas de fit (5) | pas de fit (7) |
| M1, pauses de même type | 452 | 55,705 % | 55,714 % |
| M1, type indifférent | 648 | 55,698 % | 55,689 % |
| CUT gelé | repli, 43 800 origines | 55,714 % | 55,714 % |

La règle M1 ferme 0,46 % des heures et change seulement six décisions en version longue. Précision directionnelle globale −0,014 point contre CUT (IC95 % par mois [−0,026 ; −0,005]) ; Brier pratiquement inchangé, 0,245640 contre 0,245642. Sur ces 201 heures seulement, 56,684 % contre 59,641 % pour CUT : la sélection des heures change la référence, ne pas la comparer au seuil global. La quantité de contenu n'est pas le facteur limitant démontré ; c'est un motif rare et le pilotage des décisions finales reste comparé sur les mêmes origines.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/muteswap_h1_895.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; fixtures de changement de type, préfixe et suffixe. Données individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/muteswap_h1_895.py /tmp/trame-muteswap
```
