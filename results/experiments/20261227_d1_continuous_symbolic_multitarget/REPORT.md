# J+1 · Transfert continu/symbolique multi-actifs

[Protocole avant calcul](PROTOCOL.md), H1 connu. 698 TRAIN 2018–19, 731 MONITOR 2020/21 par cible, 24 ajustements. 16 fichiers natifs vérifiés, trois lignes LTC hors année retirées ; aucune exclusion volume/médiane supplémentaire. Actifs corrélés, pas quatre réplications indépendantes. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Cible | Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---|---:|---:|---:|---:|---:|
| BTC | LAST | 57.362 % | 0.24613 | 0.000 | 0.000 | 0 / 0 |
| BTC | COUNTS | 52.097 % | 0.24881 | -5.265 | -8.883 | 96 / 126 |
| BTC | BINLOG | 57.362 % | 0.24610 | 0.000 | 0.000 | 0 / 0 |
| BTC | REAL | 55.756 % | 0.24740 | -1.606 | -4.144 | 73 / 85 |
| BTC | REALSIGN | 54.604 % | 0.24666 | -2.758 | -4.361 | 29 / 49 |
| BTC | QUAD | 54.184 % | 0.24837 | -3.178 | -6.364 | 93 / 114 |
| ETH | LAST | 55.271 % | 0.25209 | 0.000 | 0.000 | 0 / 0 |
| ETH | COUNTS | 53.585 % | 0.25345 | -1.686 | -4.420 | 62 / 74 |
| ETH | BINLOG | 55.271 % | 0.25227 | 0.000 | 0.000 | 0 / 0 |
| ETH | REAL | 56.446 % | 0.25419 | 1.175 | -1.082 | 47 / 36 |
| ETH | REALSIGN | 56.722 % | 0.25421 | 1.451 | -0.830 | 50 / 37 |
| ETH | QUAD | 54.774 % | 0.25313 | -0.497 | -3.330 | 88 / 88 |
| XRP | LAST | 56.684 % | 0.25022 | 0.000 | 0.000 | 0 / 0 |
| XRP | COUNTS | 56.128 % | 0.24755 | -0.556 | -2.730 | 48 / 58 |
| XRP | BINLOG | 56.684 % | 0.24861 | 0.000 | 0.000 | 0 / 0 |
| XRP | REAL | 55.273 % | 0.25202 | -1.411 | -3.925 | 43 / 59 |
| XRP | REALSIGN | 55.962 % | 0.25048 | -0.722 | -2.098 | 12 / 19 |
| XRP | QUAD | 55.110 % | 0.25892 | -1.574 | -4.435 | 55 / 70 |
| LTC | LAST | 53.245 % | 0.25300 | 0.000 | 0.000 | 0 / 0 |
| LTC | COUNTS | 54.997 % | 0.25069 | 1.752 | -0.979 | 104 / 90 |
| LTC | BINLOG | 53.245 % | 0.25275 | 0.000 | 0.000 | 0 / 0 |
| LTC | REAL | 55.101 % | 0.25311 | 1.856 | 0.013 | 37 / 26 |
| LTC | REALSIGN | 55.246 % | 0.25311 | 2.001 | 0.174 | 37 / 25 |
| LTC | QUAD | 52.132 % | 0.26096 | -1.113 | -4.214 | 101 / 109 |

**Conclusion** : BTC REALSIGN 54,604 % et QUAD 54,184 %, inférieurs à LAST 57,362 %. ETH REALSIGN 56,722 % vs 55,271 %, borne négative ; XRP aucun gain. LTC REALSIGN 55,246 % vs LAST 53,245 % (+2,001 pp, borne descriptive +0,174 pp), REAL 55,101 % (+1,856 pp, borne +0,013 pp). Effet exploratoire spécifique à LTC, sous 60 %, corrélation des actifs, MONITOR déjà réutilisé. Il n'établit pas le transfert du gain H1 BTC ; ne pas sélectionner modèle ou actif à partir de ces résultats. BINLOG reproduit les scores LAST sur les quatre, l'ajout de complexité QUAD ne confirme aucun gain. Aucun TWIN apparié, aucune promotion.

Rejouer : `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont logloss et scores annuels, SHA256 `64984dc0b11ee688869a3fceea607f4977c53f7ca1262153b2227132da6cf13a`. Aucun prix brut, poids ou résultat individuel publié.
