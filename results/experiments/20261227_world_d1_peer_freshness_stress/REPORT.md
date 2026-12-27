# Stress de fraîcheur du COUNT multi-actifs

Protocole avant fit 594758d0e1cbb833019728369c9947bda75afd62. 48 fits uniques et 80 évaluations, 16 SHA, deux replays identiques. Retard d'un jour simulé pour un pair ou les trois : ce n'est pas une mesure de latence réelle. FIXED conserve la table entraînée sur les données fraîches, MATCH apprend au même retard. Mêmes dates, même label, mêmes volumes valides.

| Cible | Fenêtre | LAST | FRESH | pair0 fixed/match | pair1 fixed/match | pair2 fixed/match | tous fixed/match |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51,005 % | 51,968 % | 52,451/47,282 | 51,354/48,747 | 50,805/52,535 | 52,398/51,289 |
| ETH | 2019–2019 | 56,510 % | 53,396 % | 52,241/53,346 | 53,005/55,256 | 54,249/55,393 | 53,080/55,229 |
| XRP | 2019–2019 | 58,100 % | 56,267 % | 56,161/58,100 | 56,674/55,656 | 54,879/58,296 | 51,018/58,718 |
| LTC | 2019–2019 | 53,709 % | 53,086 % | 52,523/52,523 | 51,126/51,126 | 55,518/52,155 | 48,949/51,134 |
| BTC | 2020–2021 | 57,362 % | 59,011 % | 57,656/52,003 | 58,009/58,352 | 57,883/58,339 | 53,257/54,690 |
| ETH | 2020–2021 | 55,271 % | 55,506 % | 56,253/55,270 | 54,954/55,354 | 54,871/56,142 | 54,774/53,722 |
| XRP | 2020–2021 | 56,684 % | 57,029 % | 54,879/58,164 | 54,238/58,500 | 56,184/57,507 | 51,396/54,203 |
| LTC | 2020–2021 | 53,245 % | 51,533 % | 51,776/53,887 | 50,832/53,011 | 51,137/53,013 | 47,627/53,669 |

BTC 2020/21 : FRESH 59,011 %, LAST 57,362 %. Retarder seulement ETH/XRP/LTC modifie respectivement 399/413/387 des 731 tokens, mais FIXED passe à 57,656 / 58,009 / 57,883 %. Aucune borne descriptive positive contre LAST pour les bras retardés. Tous retardés, 545/731 tokens discordants, FIXED 53,257 %, MATCH 54,690 %. Le gain du COUNT dépend donc, sur ce lot, de la fenêtre conjointe observée ; l'entraînement avec retard ne suffit pas à le retrouver. Ne pas sélectionner un retard après lecture des résultats, ni extrapoler à des secondes/minutes. Pas de preuve de latence effective, ni de transport ; pas de promotion, réserve fermée, TWIN gelé non apparié. Les autres actifs n'ont pas d'avantage robuste simultané et transporté. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
