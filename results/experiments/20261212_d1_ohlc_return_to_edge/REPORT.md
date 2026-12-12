# J+1 — Le mot de retour au bord recule face à TWIN et au retard

[Protocole](PROTOCOL.md) aba9633. Précontrôle UTC, coupure future, continuité et fixture réussis. Le test ne porte que sur **89 origines** appariées des trois novembres 2019–21, avec TRAIN successifs de 59, 89 et 118 jours. Entrée Binance M1 BTC/USDT, cible Bitstamp BTC/USD.

| Bras sur 89 jours | BA | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,076 % | 0,251636 | — |
| Corps + masques | 53,005 % | 0,250972 | 6 / 8 |
| Positions O/C | 54,116 % | 0,251602 | 6 / 7 |
| Mots | 50,783 % | 0,250971 | 6 / 10 |
| Mots retardés de 12 h | 56,338 % | 0,250538 | 7 / 6 |

Les mots perdent en 2019, 2020 et font jeu égal en 2021 ; le retard a le meilleur point descriptif, non validé. Trois mois ne permettent pas un intervalle mensuel crédible. Avec TWIN ailleurs sur les 1 826 jours, les mots donnent **54,368 %** contre **54,521 %**. Si les 40 erreurs de TWIN dans les 89 cas pouvaient être toutes corrigées, le plafond serait **56,716 %** : le support ne peut suffire à l'objectif général, indépendamment du décodeur. Aucun candidat.

Rejouer `PYTHONPATH=. python /chemin/check.py` depuis racine des archives, mono-CPU. Aucun prix ou cas publié, aucune réserve.
