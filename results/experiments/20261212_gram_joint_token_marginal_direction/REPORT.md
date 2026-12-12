# Le token le plus probable peut annoncer le mauvais sens

[Protocole](PROTOCOL.md) · [Code](check.js). Comptes fictifs de somme 12, masses de chaque signe pondérées pour le prior prévu. Les égalités ne sont pas incluses dans le dénominateur « strict ». Le calcul compare le signe d'une cellule jointe modale de (signe, amplitude) et le signe de masse **totale**, avant la décision. Les taux ci-dessous sont structurels, pas estimés sur le marché.

| Classes d'amplitude | Prior hausse | Nombre de vecteurs | Égalités cellule / marginal | Désaccords stricts |
|---:|---:|---:|---:|---:|
| 2 | 50 % | 455 | 33 / 49 | 8/386 (2,07 %) |
| 2 | 55 % | 455 | 0 / 0 | 36/455 (7,91 %) |
| 3 | 50 % | 6 188 | 628 / 784 | 198/4 984 (3,97 %) |
| 3 | 55 % | 6 188 | 0 / 0 | 696/6 188 (11,25 %) |

Avec prior 50/50 et deux amplitudes, hausse (3,4), baisse (0,5) : la plus grande classe est la baisse à 5 ; la hausse totalise pourtant 7 contre 5. À mesure qu'un token combine plusieurs champs, la direction peut se répartir sur davantage de cellules tandis que la classe adverse se concentre. Cela ne justifie pas de supprimer les champs : **ne pas déduire le signe du seul meilleur token**. Additionner les probabilités des tokens qui partagent le signe, puis appliquer le seuil fixé du pli TRAIN ; ou apprendre des têtes séparées et vérifier leur cohérence. Pour ce cadre binaire de précision équilibrée et des probabilités correctement calibrées, le seuil est le prior de hausse du pli, pas 0,5 par défaut.

La log-loss jointe décompose la perte de signe et la perte d'amplitude conditionnelle au signe. Une baisse du second terme peut améliorer la prédiction du token sans améliorer le signe. Tester explicitement les trois (token/sens/amplitude) avec une même information ; le [60,38 % auxiliaire](../20261212_d1_amplitude_predictability/REPORT.md) ne devient pas un 60,38 % de direction. Aucun modèle refait, aucun score BTC ni nouveau canon.