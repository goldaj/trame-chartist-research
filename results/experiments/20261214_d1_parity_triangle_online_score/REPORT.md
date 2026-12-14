# J+1 : le routeur peut changer chaque jour, mais ne bat pas le meilleur expert fixe

361 jours appariés en 2021. À chaque décision le routeur peut retenir le meilleur expert selon les réponses déjà connues ou revenir à TWIN. La fenêtre mesure la mémoire, pas la cadence des changements.

| Règle | Précision équilibrée | Corrections / erreurs introduites | Changements d’expert ou repli | Borne basse du gain sur TWIN |
|---|---:|---:|---:|---:|
| TWIN local | 55,997 % | 0 / 0 | – | – |
| Fenêtre 28 j | 57,925 % | 17 / 10 | 28 | −0,269 pt |
| Fenêtre 56 j | 56,551 % | 13 / 11 | 31 | −1,381 pt |
| Consensus Bitstamp + ETH Kraken fixe | 58,791 % | 31 / 21 | – | – |

Le routeur 28 j a choisi un expert 199 fois, mais seulement 27 décisions changent. Le passage fréquent d’un expert à l’autre ne suffit pas : le gain sur TWIN n’est pas confirmé et l’expert fixe fait mieux sur ce lot. Les deux autres témoins fixes : consensus tout Kraken 56,247 %, synthétique 57,090 %. Aucun 60 % ni ouverture de réserve. Le script reprend les mêmes arguments et les mêmes artefacts que `20261214_valid_parity_synthetic_unique`; aucune décision par date publiée.
