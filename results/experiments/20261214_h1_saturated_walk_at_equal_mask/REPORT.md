# H1 — désaccord M1/M5 : aucun avantage sur CUT

Sur 8 758 origines Bitstamp 2021 communes, 1 121 opposent les deux signes de marche saturée à t−5 min. Même masque d'autorisation, mais nombre de décisions modifiées propre au bras en raison du signe proposé et des cas neutres.

| Bras | Précision équilibrée | Réparations / dommages |
|---|---:|---:|
| CUT local | 53,808 % | référence |
| État M1 | 53,271 % | 195 / 242 |
| État M5 | 53,195 % | 315 / 369 |
| Dernière minute | 53,124 % | 232 / 292 |
| Rendement net | 52,952 % | 354 / 429 |

Delta M1 −0,537 pt, intervalle apparié par jour [−1,032 ; −0,056] pt ; delta M5 −0,614 pt [−1,228 ; +0,020]. Le meilleur bras du lot ne bat donc pas CUT, même s'il est nominalement moins mauvais que les deux témoins simples. Même correction parfaite de toutes les erreurs accessibles : **59,631 %**, plafond théorique, pas une prévision. Témoin exact de dernier contact compté une seule fois car identique à l'état.

Exécution après correction locale d'un déballage d'arguments (aucun critère changé, aucun score produit par la première tentative). Rejouer : `python h1_saturated_walk_at_equal_mask.py BTCUSD_bitstamp_1min_2021.csv.gz private_predictions.npz` avec les fichiers épinglés. Pas de prix ni de données réservées publiés.
