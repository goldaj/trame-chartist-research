# Multi-actifs · Concordance ordinale de trajectoire relative

La signature J1 des huit jours, centrée sur la médiane des trois autres actifs, ne bat pas les témoins. BTC PEER-TAIL récent 56,492 % vs LAST 57,362 %, COUNT 57,365 %, retard pair 54,438 %. Le gain vs retard (+2,053 points, borne +0,027) ne confirme pas la valeur directionnelle : 48 réparations/52 dégâts contre LAST (15/30 non-hausse,33/22 hausse), borne −3,040 points, −3,698 contre COUNT. 438/731 soutenus ; plafond 57,362. BTC CONCORD 54,641 et DISSENT 54,834 ; 2019 sous référence. ETH TAIL récent est strictement LAST et supérieur à un retard dégradé (borne +4,076 points), pas un nouveau savoir prédictif.

| Actif DEV | n | LAST | COUNT | CONCORD | LAG | DISSENT | LAG | TAIL | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51.005 | 51.651 | 48.409 | 50.819 | 49.294 | 51.005 | 49.675 | 50.975 |
| BTC 2020–21 | 731 | 57.362 | 57.365 | 54.641 | 54.914 | 54.834 | 57.362 | 56.492 | 54.438 |
| ETH 2019 | 365 | 56.510 | 52.652 | 49.339 | 50.592 | 54.580 | 56.510 | 56.510 | 55.323 |
| ETH 2020–21 | 731 | 55.271 | 57.356 | 51.815 | 50.796 | 50.835 | 55.271 | 55.271 | 48.034 |
| XRP 2019 | 365 | 58.100 | 56.267 | 48.017 | 53.363 | 55.724 | 57.798 | 53.688 | 48.431 |
| XRP 2020–21 | 731 | 56.684 | 55.998 | 54.241 | 48.590 | 54.946 | 56.474 | 54.866 | 52.807 |
| LTC 2019 | 365 | 53.709 | 54.557 | 53.709 | 53.709 | 53.919 | 51.607 | 54.324 | 53.401 |
| LTC 2020–21 | 731 | 53.245 | 51.372 | 53.245 | 53.245 | 52.872 | 51.887 | 53.212 | 51.538 |

0/48 bornes positives LAST,2/48 COUNT (deux alias ETH 2019), 0 conjointes ; 4/24 vraies variantes battent leur retard en borne inférieure, 10/48 alias LAST. Maximum 57,798 % XRP retard 2019 (inférieur à LAST), plafond max59,431 % ETH retard 2019. Aucun 60 %. Les résultats appariés ne sont pas indépendants. 

[Protocole avant fit](PROTOCOL.md), `3dc5dee0590cd9080f9c789ecf025736b38db8a8`, [code](check.py), [agrégats](metrics.json). 16/16 parents BA,16 SHA,1 225 géométries,6 561 mots,3 084/2 632/4 611 distinctions,188 préfixes, deux reprises 3,126/3,190 secondes, SHA `bca5e0676ab83e10b588e318ce34d3a6bbdc6b8190a4f449312f4b79534a1ae1`. Rejouer avec les six racines D1 du parent, mono-thread. 64 évaluations/rejeux dont48 nouvelles par bras/actif/fenêtre, pas 48 stratégies. Aucun prix ou donnée par cas, réserve fermée.
