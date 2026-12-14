# Horloge corrigée : le financement retrouve sa couverture, pas un gain confirmé

Appariement par créneau, embargo sur la milliseconde réelle et fenêtre de fraîcheur conservée. TRAIN chronologique T4 2020 : 2 123 heures et 67 jours ; MONITOR 2021 : **8 455 heures / 365 blocs jour et 275 jours / 12 blocs mois**. Le modèle garde ou change d'algorithme à chaque prévision.

| Variante | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 53,725 % | 56,298 % |
| Dissidence et prix BTC | 53,765 % | 54,282 % |
| + Taux de financement BTC | 54,037 % | 51,260 % |
| + Écart ETH−BTC | 53,821 % | 53,647 % |
| + Écart et variation | 53,820 % | 54,467 % |
| + Écart retardé d'un jour | 53,553 % | 50,381 % |

Le taux BTC seul H+1 est au-dessus de CUT de **0,312 point**, avec 248 réparations/220 dégâts et 830 changements de branche (repli inclus), mais IC95 % [−0,219 ; +0,865] points. Sur le même lot contre le témoin prix BTC, gain **0,272 point**, IC [−0,104 ; +0,672]. L'écart ETH−BTC n'ajoute pas de gain fiable et tous les bras J+1 restent sous TWIN. Aucun seuil de 60 % atteint. L'horloge corrigée lève le défaut de couverture du premier test ; ne pas relancer des variantes optimisées sur cette cohorte.

Archives et SHA vérifiés, fixture avec décalage réel de quelques ms : le nouveau taux n'est pas utilisable sur l'origine exactement à l'heure nominale et l'ancien reste actif s'il est assez frais. Permutation du futur sans effet sur le préfixe. Aucun prix ou résultat individuel diffusé, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_funding_spread_slot_replay.py RACINE MANIFESTE.json SEUILS_NATIFS.json`. La limite de réception indépendante subsiste.
