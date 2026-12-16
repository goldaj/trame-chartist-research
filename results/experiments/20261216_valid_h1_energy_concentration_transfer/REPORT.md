# VALID — Concentration d’amplitude : un transfert asymétrique
1 844 observations de TRAIN communes sur novembre 2017–19, 652 et 669 heures de test (novembre 2020 et 2021). La meilleure cohérence concerne **la concentration Bitstamp pour prédire l’amplitude Binance**, pas l’inverse. À prévisions mises à jour après notation :

| Cible depuis source | Exact 2020 sans/avec | Exact 2021 sans/avec | Écart Brier 2020 / 2021 |
|---|---:|---:|---:|
| Binance depuis Bitstamp | 27,15 / 29,14 % | 25,41 / 27,06 % | −0,001386 / −0,000975 |
| Binance depuis Binance | 28,07 / 28,83 % | 28,10 / 27,35 % | −0,000066 / −0,000332 |
| Bitstamp depuis Bitstamp | 27,61 / 26,84 % | 29,45 / 27,80 % | −0,001277 / −0,000792 |
| Bitstamp depuis Binance | 28,07 / 27,15 % | 27,95 / 28,25 % | +0,000568 / −0,000090 |

Le transfert Bitstamp→Binance garde un écart similaire en mode figé : **+2,15 et +1,35 points** en exact. Le réapprentissage n'explique donc pas à lui seul ces gains sur cet échantillon. L'intervalle Brier en ligne du transfert exclut zéro en 2020, mais pas en 2021 ; chaque mois n'a que cinq blocs et les places sont corrélées. En 2021, le témoin natif Binance sans concentration prédit mieux en exact que le transfert. Pas de transfert robuste établi, pas de test de direction, aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats et empreintes](results.json).
