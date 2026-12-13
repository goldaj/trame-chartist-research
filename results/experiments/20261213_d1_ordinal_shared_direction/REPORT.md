# D1 · Partager l’apprentissage avec l’amplitude affaiblit le signe

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **1 826 dates** avant 2022, mêmes 14 champs, seuil directionnel et cible UTC que TWIN. La fixture ordinale vérifie monotonie et réponse à un signal simple (maillage synthétique affiné après le rejet de deux seuils adjacents produisant des cibles identiques). Rejeu exact des décisions TWIN, garde minuit et ordre des cinq probabilités du vrai modèle vérifiés.

| Décodeur | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Logistique centrale, signe seul | 54,707 % | 0,247484 | 62 / 56 |
| Cinq seuils, pente partagée | 51,267 % | 0,248565 | 140 / 195 |
| Quatre cibles d’amplitude permutées dans TRAIN | 49,657 % | 0,248856 | 243 / 323 |

Partage réel − logistique centrale : **−3,44 points** (IC 95 % apparié mensuel [−5,26 ; −1,76]). La logistique centrale gagne seulement **+0,187 point** contre TWIN (IC [−0,90 ; +1,27]). Le vrai partage résiste mieux que le placebo mais conserve une pente commune aux cinq tâches, qui n’est pas utile au signe ici. Ne pas promouvoir le gain ponctuel du bras simple. Résultat limité à ce partage complet de pente, pas à tout apprentissage multitâche. Aucun prix ou cas publié, réserve fermée.
