# Élagage Pareto d'un nœud constant : exigence de pureté

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/bbe535f40449eb89e0f3937c87ff47b9cf45369a/research/glass_ceiling/20261228_d1_constant_node_pareto_gate/PROTOCOL.md). 174 760 vérifications exhaustives de mots binaires de prédictions/labels et parent constant (longueurs1–8). Parité exacte des feuilles et flips B sur six TRAIN de [l'arbre J+1](../../results/experiments/20261228_d1_honest_prefix_tree/REPORT.md), aucune nouvelle prévision.

## Identité

Un parent constant c prédit toujours c. Tout changement prédit donc 1−c. Dans le masque des décisions changées, une correction est nécessairement une cible 1−c, une dégradation est une cible c. Les deux autres compteurs sont nuls. Dès lors, exiger `R0≥H0 et R1≥H1 et gain brut>0` équivaut exactement à un masque non vide **sans aucune dégradation**. Ce Pareto local est bien plus exigeant que rechercher une hausse d'exactitude équilibrée. L'exigence de support B≥5 par classe s'ajoute à la pureté; elle ne la remplace pas.

## Audit des nœuds effectivement évalués

| TRAIN avant | Nœuds examinés | Support B suffisant | Gain BA B>0 | Gain brut B>0 | Acceptés | Feuilles finales |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 42 | 30 | 9 | 8 | 0 | 2 |
| 2016 | 62 | 54 | 8 | 8 | 0 | 2 |
| 2017 | 75 | 56 | 17 | 15 | 0 | 2 |
| 2018 | 96 | 73 | 23 | 18 | 0 | 2 |
| 2019 | 104 | 91 | 25 | 21 | 0 | 2 |
| 2020 | 123 | 105 | 34 | 30 | 0 | 2 |
| Total | 502 | 409 | 116 | 100 | 0 | — |

**116 nœuds avec gain BA B strictement positif et support suffisant sont tous impurs; 100 gains bruts positifs aussi.** Sur TRAIN récent seul, 34/105 nœuds de support suffisant ont un gain BA positif mais aucune pureté. Les six arbres retombent donc à deux racines sans qu'un seul raffinement local ait été retenu. Les nœuds sont imbriqués et réutilisent B pour choisir la structure : ils ne constituent pas des tests indépendants et ne démontrent pas l'existence de gains prospectifs. Ne pas interpréter le collapse comme absence de toute information ; il montre ce qu'interdit ce critère local.

Sous hypothèse **fictive** de k corrections indépendantes ayant chacune chance q de réussir, la probabilité de satisfaire la pureté est q^k. À q=.6, 5 flips donnent7,776 %, 10 donnent0,605 %, 20 donnent0,00366 %. Même à q=.8, 20 flips donnent1,153 %. Ce n'est pas une estimation de q sur le marché. 

La suite méthodologique raisonnable est un critère d'amélioration BA apparié sur B, tenant compte de la dépendance temporelle, avec limite du dommage net et preuve de transport ; le sélectionner avant toute nouvelle expérience et ne pas qualifier cette relecture de validation d'une règle relâchée.

Reproduction : `node run.js <CSV borné lignes 1–3654>`, V8 monothread 0,23 s. FNV1a64 8bc16902c74ab2e0; seules clés TRAIN avant2020 recomposées; aucun prix/cas/poids/structure de feuilles exportés. Aucun nouveau fit DEV et réserve fermée.
