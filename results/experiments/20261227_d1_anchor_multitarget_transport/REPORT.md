# J+1 · Décomposition clôture/ancre multi-actifs

[Protocole avant calcul](PROTOCOL.md), H1 et D1 BTC connus. 727 TRAIN 2018–19, 731 MONITOR 2020/21 par cible, 24 ajustements. 16 fichiers natifs vérifiés ; trois lignes LTC hors année retirées. Actifs corrélés, pas quatre réplications indépendantes. Fixtures PASS, deux exécutions identiques, aucune réserve 2022–26.

| Actif | Bras | BA clôture | BA autre cible ancre (diagnostic) | Δ LAST pp | Borne 5% pp |
|---|---|---:|---:|---:|---:|
| BTC | LAST | 57.362 % | 35.067 % | 0.000 | 0.000 |
| BTC | ANCHOR | 44.572 % | 57.388 % | -12.790 | -17.494 |
| BTC | RESID | 54.288 % | 34.580 % | -3.074 | -6.176 |
| BTC | CROSS | 57.362 % | 35.067 % | 0.000 | 0.000 |
| BTC | DOM | 54.583 % | 41.229 % | -2.779 | -4.377 |
| BTC | LAG | 55.152 % | 45.534 % | -2.210 | -5.598 |
| ETH | LAST | 55.271 % | 31.503 % | 0.000 | 0.000 |
| ETH | ANCHOR | 53.819 % | 42.675 % | -1.451 | -4.695 |
| ETH | RESID | 52.646 % | 32.271 % | -2.624 | -5.776 |
| ETH | CROSS | 55.271 % | 31.503 % | 0.000 | 0.000 |
| ETH | DOM | 55.271 % | 31.503 % | 0.000 | 0.000 |
| ETH | LAG | 55.271 % | 31.503 % | 0.000 | 0.000 |
| XRP | LAST | 56.684 % | 34.712 % | 0.000 | 0.000 |
| XRP | ANCHOR | 53.215 % | 46.058 % | -3.469 | -6.979 |
| XRP | RESID | 53.030 % | 30.009 % | -3.654 | -6.545 |
| XRP | CROSS | 56.684 % | 34.712 % | 0.000 | 0.000 |
| XRP | DOM | 56.389 % | 40.011 % | -0.295 | -2.427 |
| XRP | LAG | 56.276 % | 37.513 % | -0.408 | -1.803 |
| LTC | LAST | 53.245 % | 34.041 % | 0.000 | 0.000 |
| LTC | ANCHOR | 53.529 % | 43.335 % | 0.283 | -2.741 |
| LTC | RESID | 50.430 % | 32.380 % | -2.815 | -5.625 |
| LTC | CROSS | 53.245 % | 34.041 % | 0.000 | 0.000 |
| LTC | DOM | 50.231 % | 37.758 % | -3.015 | -5.283 |
| LTC | LAG | 55.678 % | 40.750 % | 2.433 | 0.245 |

**Conclusion** : LAST reste à 53,245–57,362 % sur la clôture, mais seulement 31,503–35,067 % sur le déplacement d'ancre pour chacun des quatre actifs. Concordance brute des cibles BTC 70,999 %, ETH 71,272 %, XRP 69,904 %, LTC 72,914 %. La cible d'ancre est une moyenne log high/low, pas un prix tradable. L'ancien diagnostic RESID BTC à 65,420 % sur l'ancre tombe à 34,580 % quand la période TRAIN est raccourcie à 2018–19 : effet instable, pas une découverte robuste. LTC LAG 55,678 % contre LAST 53,245 % (+2,433 pp, borne descriptive +0,245 pp), intéressant exploratoirement, mais non confirmé hors échantillon de recherche et inférieur à 60 %. Les autres actifs n'améliorent pas LAST ; CROSS strictement identique aux décisions LAST pour tous. Aucune hypothèse de microstructure démontrée, pas de réentraînement de cible alternative ni de retune du MONITOR, aucune promotion ou TWIN apparié.

Rejouer : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `99810812773606c49c7baab247f22045230822df55770b94b57b1ce895d1cc7e`. Aucun prix brut, poids ou résultat individuel publié.
