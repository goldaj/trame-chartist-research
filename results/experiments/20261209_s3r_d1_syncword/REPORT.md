# D1-790 · SYNCWORD

Quatre états sont possibles au début de la phrase. Lire chaque bougie comme une rotation ou une fusion permet de fermer lorsque **tous les départs ont la même arrivée**. En M1 cela arrive sur **1 560 jours sur 1 826 (85,4 %)**, après 25,0 minutes en moyenne. Cette certitude décrit l’automate, pas le cours : **53,222 % à J+1 contre 54,521 % pour TWIN**, soit **−1,298 point** (IC 95 % par blocs mois [−3,017 ; +0,525], 214 décisions changées).

| Coupe | Émissions MONITOR | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Un seul état, M1 | 1 560 | 53,256 % | 53,222 % |
| Deux états suffisent, M1 | 1 781 | 51,690 % | 53,088 % |
| Mèche retardée, M1 | 1 456 | 52,628 % | 53,603 % |
| Un seul état, M5 | 602 | 54,639 % | 54,385 % |
| TWIN | — | 54,521 % | 54,521 % |

Le point brut du M5 court est légèrement au-dessus de TWIN et le M5 long en dessous ; aucun gain établi. Les 365 émissions TRAIN M1 contre 159 en période courte ne donnent pas mieux (−0,034 point, IC [−0,530 ; +0,449]). Brier 0,247683 contre 0,247736 pour TWIN, distinct de la direction. Le jouet confirme qu’une suite de rotations seules préserve toujours l’incertitude initiale.

[Protocole](PROTOCOL.md) prépublié (`6ac91692e10121f6a113616613c557779303cadf`), [code et fixtures](../../../research/token_grammar/syncword_d1_790.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`d0f8404ab8f4b703744de6129168605d950574a5c39992a402890ee4c9a18078`) et des sorties privées (`d10f3d96700d2db306378d413621b1b41ef9a92aeedff7744d4ddf40efb29bf2`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.syncword_d1_790 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
