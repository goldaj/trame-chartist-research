# D1-789 · WICKDIALECT

Chaque clause choisit la règle de la suivante : opposition des corps si la dernière mèche dominante pointe contre son corps, répétition sinon. La règle change réellement : **12 924 bascules sur 1 749 jours**, soit **95,8 % des 1 826 jours**. Malgré cela, elle donne **53,233 % à J+1 contre 54,521 % pour TWIN**, soit **−1,288 point**, IC 95 % par blocs mois [−2,568 ; −0,043], 192 choix modifiés.

| Parseur | Émissions MONITOR | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| M1, règle selon la dernière mèche | 1 818 | 52,748 % | 53,233 % |
| M1, alternance automatique | 1 818 | 53,309 % | 53,428 % |
| M1, répétition fixe | 1 818 | 53,004 % | 54,368 % |
| M1, opposition fixe | 1 819 | 54,217 % | 54,793 % |
| M5, règle selon la dernière mèche | 1 824 | 53,130 % | 53,308 % |
| TWIN | — | 54,521 % | 54,521 % |

La règle dynamique est sous l’opposition fixe de −1,560 point (IC apparié [−2,921 ; −0,216]). L’opposition fixe reste un témoin : son avance nominale de 0,272 point sur TWIN n’est pas une preuve indépendante. En M1, le TRAIN long passe de 609 à 1 188 jours avec token et déplace le candidat de +0,484 point (IC [−0,706 ; +1,683]). L’échec porte sur le routage selon la dernière mèche, pas sur tout découpage dynamique.

[Protocole](PROTOCOL.md) prépublié (`99e551d92ee090e62c13d1475ee2916023e28f5b`), [code et fixtures](../../../research/token_grammar/wickdialect_d1_789.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`1fb5faff6ce1ce2898d86e93fff93c3e03f456c52d898c4c712bf0cf906af96c`) et des sorties privées (`17caa96fd67bfa9066774ce41e930a5fe0b184a904658e7993ce67ec3a05ca6e`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wickdialect_d1_789 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
