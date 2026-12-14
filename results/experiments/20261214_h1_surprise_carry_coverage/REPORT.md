# H+1 — la mémoire augmente les tokens, pas la qualité de correction

Sur **8 757 heures 2021**, 2 026 tokens fermés avec la mémoire au lieu de 1 861 avec reset (+8,87 %). Cela donne **1 738 contre 1 659** heures avec un vote non neutre. 1 651 sont communes, dont 64 avec votes opposés. Les heures exclusivement activées sont 87 côté mémoire (35 erreurs CUT) et 8 côté reset (6 erreurs CUT). Quand on compte les **bonnes corrections effectivement votées**, et non toutes les erreurs accessibles, 37 ne sont apportées que par la mémoire et 19 ne le sont que par le reset.

| Bras | BA locale | BA globale avec repli CUT | Réparations / dégâts |
|---|---:|---:|---:|
| CUT | 53,814 % | 55,714 % | — |
| Mémoire | 52,633 % | 55,479 % | 409 / 513 |
| Reset | 52,681 % | 55,489 % | 391 / 491 |
| Signe net, même masque mémoire | 52,226 % | 55,396 % | 442 / 581 |
| Signe net, même masque reset | 52,341 % | 55,419 % | 418 / 547 |

La mémoire organise un peu mieux les heures activées que le seul signe net, sans battre CUT ni le reset. Son intervalle par jours face à CUT reste négatif **[−1,850 ; −0,535] points**. Même avec un arbitre parfait corrigeant chaque erreur de l’union des masques, la borne globale est **57,503 %**, non un résultat de prévision. Il faudrait une autre source de corrections, pas uniquement davantage d’émissions de ce mot.

Rejeu causal à préfixe et remise à zéro sur trou vérifiés, fin de fenêtre à t−1h, empreintes Bitstamp et de référence dans le [code](surprise_carry_coverage.py). Aucun fit ni réserve ouverte. `python surprise_carry_coverage.py input/BTCUSD_bitstamp_1min_2021.csv.gz exotic54/private_predictions.npz`.
