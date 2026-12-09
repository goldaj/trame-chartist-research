# D1-752 · QUOTEHANDOFF

**Pas de gain à J+1.** Quand BTC/USD et ETH/BTC évoluent en sens opposés, le token se ferme si le terme dominant change entre deux heures sans que les deux signes individuels changent. La somme des log-rendements est un proxy inter-places et non une transaction ETH/USD. La minute apporte une mesure de proportion des mouvements qui confirment la direction horaire BTC. Les fixtures séparent le premier conflit de son basculement et montrent qu’une nouvelle heure ne change pas la fermeture.

**337 jours admissibles** en TRAIN 2020 et **358 jours communs** en MONITOR 2021. Basculement strict sur **238 jours (66,48 %)**, après 11,47 h en moyenne. La référence à 55,941 % dans le tableau concerne uniquement ces 358 jours appariés.

| Variante | Jours fermés MONITOR | BA sur les 358 jours |
|---|---:|---:|
| TWIN | — | 55,941 % |
| Basculement synchronisé + champ minute | 238 | 54,807 % |
| Même basculement, sans champ minute | 238 | 55,079 % |
| Première opposition des signes | 358 | 54,745 % |
| Basculement avec ETH/BTC décalé d'une heure | 235 | 52,633 % |

Le modèle principal change dix décisions et cède 1,134 point à TWIN (IC apparié par mois 95 % [−3,425 ; +0,848]). La minute ne dépasse pas le témoin qui enlève son champ à masque égal. Sur les **1 826 jours** de la cohorte pleine, la variante donne **54,292 %**, contre **54,521 %** pour TWIN, qui reste intact en dehors du support et sur les fragments ouverts. Résultat exploratoire limité à deux ans de données ETH/BTC vérifiées dans ce lot. Il ne justifie pas une extension ou une sélection sur le même lot. Réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel publié.

[Protocole préalable](PROTOCOL.md), [code](../../../research/token_grammar/quotehandoff_d1_752.py), [agrégats et Brier](metrics.json). Deux répliques identiques des métriques et de l’archive privée. Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/quotehandoff_d1_752.py <sortie>`.
