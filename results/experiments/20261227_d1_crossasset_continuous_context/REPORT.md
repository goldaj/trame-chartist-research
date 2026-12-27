# J+1 · Contexte multi-actifs continu retardé

[Protocole avant calcul](PROTOCOL.md). Tentative DFII10 cible 2003–2021 (source [FRED](https://fred.stlouisfed.org/series/DFII10)) expirée sans données, aucun calcul sur taux. Pivot : 690 TRAIN 2018–19, 731 MONITOR 2020/21 par cible, 24 ajustements. 16 fichiers natifs vérifiés, trois lignes LTC hors année retirées ; aucune exclusion volume/médiane supplémentaire. Actifs corrélés. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Cible | Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Δ LOCAL pp | Borne 5% pp |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | LAST | 57.362 % | 0.24620 | 0.000 | 0.000 | 3.766 | 2.189 |
| BTC | LOCAL | 53.596 % | 0.24661 | -3.766 | -5.365 | 0.000 | 0.000 |
| BTC | MARKET | 54.626 % | 0.24711 | -2.736 | -4.590 | 1.030 | -0.867 |
| BTC | DETAIL | 56.636 % | 0.24517 | -0.726 | -3.529 | 3.040 | 1.063 |
| BTC | MARKET-LAG | 53.072 % | 0.24948 | -4.290 | -6.618 | -0.524 | -2.382 |
| BTC | DETAIL-LAG | 52.796 % | 0.24820 | -4.566 | -7.350 | -0.800 | -3.313 |
| ETH | LAST | 55.271 % | 0.25208 | 0.000 | 0.000 | -0.733 | -2.933 |
| ETH | LOCAL | 56.003 % | 0.25439 | 0.733 | -1.601 | 0.000 | 0.000 |
| ETH | MARKET | 56.791 % | 0.25401 | 1.520 | -1.009 | 0.787 | -1.385 |
| ETH | DETAIL | 53.585 % | 0.25660 | -1.686 | -3.977 | -2.418 | -4.723 |
| ETH | MARKET-LAG | 54.898 % | 0.25576 | -0.373 | -2.537 | -1.106 | -3.512 |
| ETH | DETAIL-LAG | 56.031 % | 0.25447 | 0.760 | -1.671 | 0.028 | -2.045 |
| XRP | LAST | 56.684 % | 0.25023 | 0.000 | 0.000 | 0.294 | -1.529 |
| XRP | LOCAL | 56.390 % | 0.25089 | -0.294 | -2.127 | 0.000 | 0.000 |
| XRP | MARKET | 56.390 % | 0.25084 | -0.294 | -2.205 | 0.000 | -1.048 |
| XRP | DETAIL | 56.215 % | 0.25092 | -0.469 | -2.161 | -0.176 | -0.990 |
| XRP | MARKET-LAG | 55.598 % | 0.25128 | -1.086 | -3.443 | -0.793 | -2.599 |
| XRP | DETAIL-LAG | 56.252 % | 0.25241 | -0.432 | -2.417 | -0.139 | -1.615 |
| LTC | LAST | 53.245 % | 0.25299 | 0.000 | 0.000 | -1.384 | -3.077 |
| LTC | LOCAL | 54.629 % | 0.25304 | 1.384 | -0.468 | 0.000 | 0.000 |
| LTC | MARKET | 55.145 % | 0.25162 | 1.899 | -1.096 | 0.516 | -2.237 |
| LTC | DETAIL | 54.232 % | 0.25178 | 0.986 | -1.683 | -0.398 | -2.961 |
| LTC | MARKET-LAG | 54.377 % | 0.25342 | 1.131 | -1.188 | -0.253 | -2.219 |
| LTC | DETAIL-LAG | 54.697 % | 0.25113 | 1.452 | -0.818 | 0.068 | -1.947 |

**Conclusion** : DETAIL BTC 56,636 % vs LOCAL 53,596 % (+3,040 pp ; borne descriptive +1,063 pp) avec retard d'un jour, DETAIL-LAG 52,796 %. Cela indique un apport possible pour le modèle continu face à son propre témoin, mais DETAIL reste inférieur à LAST 57,362 %. ETH MARKET 56,791 % vs LOCAL 56,003 %, borne négative ; XRP et LTC aucun gain établi contre LOCAL. Effet spécifique à une méthode, un actif et un lot déjà exploré ; pas de transfert ni preuve d'accès temps réel. Pas de retune, aucune promotion, aucun TWIN apparié. Poursuivre le transfert verrouillé et distinguer véritable nouvelle information et réparation d'un modèle faible.

Rejouer : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont logloss et par année, SHA256 `dbc7edf3c131550656b8eb3bb77205ce01bddb8f651a0f0b82c95ee45d843036`. Aucun prix brut, poids ou résultat individuel publié.
