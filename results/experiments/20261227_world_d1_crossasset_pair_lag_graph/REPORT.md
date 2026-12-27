# WORLD J+1 · Graphe de prédiction paire par paire

[Protocole avant calcul](PROTOCOL.md). 720 TRAIN 2018–19, 731 MONITOR 2020/21 par cible, 28 ajustements. 16 fichiers natifs vérifiés ; trois lignes LTC hors année retirées. Actifs corrélés ; pas de conclusion pour autres actifs absents ni pour le bot. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Cible | Bras | BA | Δ LAST pp | Borne 5% pp | Δ OWN pp | Borne 5% pp | Changements |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | LAST | 57.362 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| BTC | OWN | 57.362 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| BTC | PAIR_ETH | 52.341 % | -5.021 | -8.008 | -5.021 | -8.008 | 209 |
| BTC | PAIR_XRP | 53.419 % | -3.943 | -7.256 | -3.943 | -7.256 | 207 |
| BTC | PAIR_LTC | 57.362 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| BTC | ALL | 52.990 % | -4.372 | -7.506 | -4.372 | -7.506 | 193 |
| BTC | LAG_ALL | 54.617 % | -2.745 | -5.471 | -2.745 | -5.471 | 136 |
| ETH | LAST | 55.271 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| ETH | OWN | 55.271 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| ETH | PAIR_BTC | 55.271 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| ETH | PAIR_XRP | 55.271 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| ETH | PAIR_LTC | 55.271 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| ETH | ALL | 53.361 % | -1.910 | -4.194 | -1.910 | -4.194 | 162 |
| ETH | LAG_ALL | 55.450 % | 0.180 | -1.144 | 0.180 | -1.144 | 35 |
| XRP | LAST | 56.684 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| XRP | OWN | 56.684 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| XRP | PAIR_BTC | 52.941 % | -3.743 | -6.580 | -3.743 | -6.580 | 209 |
| XRP | PAIR_ETH | 52.666 % | -4.018 | -6.953 | -4.018 | -6.953 | 209 |
| XRP | PAIR_LTC | 56.684 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| XRP | ALL | 54.203 % | -2.481 | -4.994 | -2.481 | -4.994 | 159 |
| XRP | LAG_ALL | 56.684 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | LAST | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | OWN | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | PAIR_BTC | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | PAIR_ETH | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | PAIR_XRP | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | ALL | 53.245 % | 0.000 | 0.000 | 0.000 | 0.000 | 0 |
| LTC | LAG_ALL | 53.254 % | 0.009 | -0.811 | 0.009 | -0.811 | 19 |

**Conclusion** : OWN égale LAST sur les quatre cibles ; aucun arc individuel ni ALL ne dépasse descriptivement LAST. Certaines paires détériorent même fortement le score (BTC/ETH, XRP/BTC ou XRP/ETH), plusieurs laissent la décision intacte. LAG_ALL ETH 55,450 % contre LAST 55,271 %, LTC 53,254 % contre 53,245 %, bornes négatives. La direction retardée d'une autre courbe seule ne corrige pas la cible sur ces dates. Pas de sélection de paire après résultats ; aucun TWIN apparié, aucune promotion. Étude événementielle, ne démontre ni causalité économique ni disponibilité effective.

Rejouer : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont scores annuels, SHA256 `e5a4ccd0323ccdaf5c7fc1f30e9c0b170098c9a601077b9dcc639170361b0889`. Aucun prix brut, poids ou résultat individuel publié.
