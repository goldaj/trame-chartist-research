# D1-753 · CLIPTREE

**La minute ne ferme jamais cette grammaire sur MONITOR.** Deux lectures saturent les sommes partielles entre −1 et +1 ; l’une cumule depuis la gauche, l’autre compose un arbre équilibré. Elles ne sont pas équivalentes en général : la fixture [1,1,−1,−1] donne −1 contre 0 à 4 h, et un suffixe ne change pas la preuve. Avec la saturation seulement au dernier stade, les deux calculs additionnent les mêmes valeurs, donc aucune fermeture (test sur données historiques et trajectoires simulées).

Sur **1 826 jours** 2017–21, la règle à la minute ne sépare aucun signe à 4, 8 ou 16 h. Sur les mêmes jours à 5 minutes, **123 fermetures (6,74 %)**, en moyenne à 15,15 h. Diagnostic après le test : au moins une saturation intermédiaire dans 164 jours à la minute, contre 1 314 à 5 min ; au moins un écart numérique aux trois préfixes dans **90** jours à la minute et **1 062** à 5 min. La valeur absolue médiane du déplacement ramené au trajet vaut **8,86 %** à la minute contre **22,69 %** à 5 min. C’est le même marché, mais le trajet mesuré sur moins de clôtures est plus court ou égal, donc la division entre plus souvent dans la zone où les deux lectures diffèrent. On ne change pas le seuil après observation.

| Lecture | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| TWIN | 54,521 % | 54,521 % |
| Minute, aucun signe différent | 54,521 % | 54,521 % |
| 5 min | 54,555 % | 54,368 % |
| Heure 8 fixe, minute | 53,673 % | 53,732 % |

TRAIN court 705 jours 2015–16, long 1 433 jours 2013–16 ; mêmes dates MONITOR. La ligne minute reproduit TWIN parce qu’elle n’agit jamais, pas parce que la grammaire égale son niveau de prévision. Le léger écart de la variante 5 min à TRAIN court n’établit aucun gain. La grammaire est comptée une seule fois car elle a produit des tokens et un backtest effectif à 5 min. Réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel publié. Or non testé ici.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/cliptree_d1_753.py), [métriques](metrics.json), [diagnostic des saturations](describe_saturation.py). Agrégats et sorties privées répliqués à l’octet. Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/cliptree_d1_753.py <sortie>`.
