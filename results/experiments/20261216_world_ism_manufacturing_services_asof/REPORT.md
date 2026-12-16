# WORLD — Même mois ISM, deux horloges : 48 à 96 heures d'écart

Suite à [l'exclusion du GSCPI rétrospectif](../20261216_world_supply_chain_index_prelaunch/REPORT.md), cinq paires de communiqués originaux ISM (10 h ET, reprises sous signature de l'éditeur) ont été appariées. Toutes les valeurs de délais restent au-dessus de 50, mais les **variations** de secteurs se contredisent en juillet et septembre et divergent en novembre (industrie baisse, services stables).

| Mois de référence | Industrie | Services | Délai de parution services |
|---|---:|---:|---:|
| Juillet 2021 | 72,5 | 72,0 | 48 h |
| Août | 69,5 | 69,6 | 48 h |
| Septembre | 73,4 | 68,8 | 96 h |
| Octobre | 75,6 | 75,7 | 48 h |
| Novembre | 72,2 | 75,7 | 48 h |

Sources par édition : [juillet industrie](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-59-5-july-2021-manufacturing-ism-report-on-business-301345349.html) et [services](https://www.prnewswire.com/news-releases/services-pmi-at-64-1-july-2021-services-ism-report-on-business-301347632.html) ; [août industrie](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-59-9-august-2021-manufacturing-ism-report-on-business-301366785.html) et [services](https://www.prnewswire.com/news-releases/services-pmi-at-61-7-august-2021-services-ism-report-on-business-301368818.html) ; [septembre industrie](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-61-1-september-2021-manufacturing-ism-report-on-business-301389267.html) et [services](https://www.prnewswire.com/news-releases/services-pmi-at-61-9-september-2021-services-ism-report-on-business-301392265.html) ; [octobre industrie](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-60-8-october-2021-manufacturing-ism-report-on-business-301412353.html) et [services](https://www.prnewswire.com/news-releases/services-pmi-at-66-7-october-2021-services-ism-report-on-business-301414681.html) ; [novembre industrie](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-61-1-november-2021-manufacturing-ism-report-on-business-301433617.html) et [services](https://www.prnewswire.com/news-releases/services-pmi-at-69-1-november-2021-services-ism-report-on-business-301436832.html).

Joindre les services à la sortie industrie expose fictivement **288 origines sur une grille d’une heure**, pas 288 constats indépendants. Pendant cet intervalle, le token peut porter industrie nouvelle + services du mois précédent clairement datés (ou services manquants si on exige le même mois). Comparer désaccord sectoriel à l'âge/état de parution et à chacun des secteurs seul. Horodatage de communiqué public, pas latence de réception mesurée. Pas de score de marché ; `node check.mjs` refait dates et comptes.