# D1-755 · TAILRANK

**Le rang de deux heures peut s’inverser uniquement par leurs cinq dernières minutes, sans avantage sur TWIN.** Le rapport déplacement signé/trajet mesure l’intensité directionnelle de chacune. La règle coupe quand la hiérarchie observée sur les trajets entiers est l’inverse de la hiérarchie après retrait des dernières minutes, alors que le signe des deux heures ne change pas. Les deux heures sont closes à la preuve. Les fixtures séparent un vrai changement de rang d'une inversion de signe et un suffixe ne recalcule pas la coupe.

Sur **1 826 jours** 2017–21, **1 414** fermetures à la minute (77,44 %) en moyenne à 10,37 h. Les 705 exemples TRAIN courts (2015–16) et 1 433 longs (2013–16) précèdent l’embargo fixé.

| Lecture | Jours fermés | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Retrait de la fin M1, signes stables | 1414 | 52,690 % | 53,656 % |
| Retrait du début M1, signes stables | 1465 | 52,758 % | 52,639 % |
| Retrait de la fin M1, signes libres | 1615 | 54,071 % | 54,258 % |
| Retrait de la fin avec bougies 5 min | 1392 | 53,275 % | 53,029 % |

Le modèle principal change **165 décisions**, cède **0,864 point** à TWIN (IC apparié par mois 95 % [−2,113 ; +0,424]) et gagne nominalement **0,966 point** par rapport à son propre TRAIN court. La variante sans condition de signes donne un meilleur chiffre avec TRAIN long ; sa couverture de fermeture diffère et les jours ouverts conservent TWIN. Aucun repère indépendant, aucun ordre, réserve 2022–26 fermée, or non testé ici.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/tailrank_d1_755.py), [agrégats et Brier](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tailrank_d1_755.py <sortie>`.
