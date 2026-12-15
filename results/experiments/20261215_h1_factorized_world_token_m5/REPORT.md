# H+1 · Vocabulaire complet, mais aucun gain de prévision

Sur les bougies M5 réelles, les **38 combinaisons alignées** et les **50 décalées** prédites par la [fixture grammaticale](../20261215_gram_factorized_multiscale_volume/REPORT.md) sont toutes déjà vues en 2019. Aucun jeton hors dictionnaire en 2020 ou 2021. Malgré une couverture complète et deux façons de lisser la fréquence de hausse, le signal ne dépasse pas CUT de façon stable.

| Bras | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Paire courte/longue | 56,745 % | 53,470 % |
| Triplet, lissage vers la prévalence TRAIN | 56,946 % | 53,412 % |
| Triplet factorisé, lissage vers la paire | 56,899 % | 53,412 % |
| Témoin factorisé avec lecture courte déplacée | 56,733 % | 53,549 % |

Le triplet factorisé répare 89 décisions et en dégrade 124 en 2021, écart −0,401 point (IC apparié par semaines [−0,709 ; −0,129]); le Brier est aussi un peu moins bon que CUT. Les triplets joint et factorisé atteignent la même BA arrondie en 2021 mais **ne font pas les mêmes décisions**. Le manque de couverture n’explique pas l’échec dans cet alphabet réduit. Cela n'exclut pas l'utilité de factoriser un vocabulaire beaucoup plus riche, et ne justifie pas de relancer ces mêmes champs avec d’autres pseudo-comptes sur ce lot.

[Protocole](PROTOCOL.md) fixé au commit `e4212687ce016fee6c38b5975a9052b933a2d29f`. TRAIN 8 756 origines en 2019; bougies M5 complètes terminant t−1h. Mutation d’une bougie t, lacune et mutation des labels hors TRAIN vérifiées. `python check.py <archive-Bitstamp-M1> <CUT-gelé>`; [scores](metrics.json), [code et empreintes](check.py). Réserve fermée.