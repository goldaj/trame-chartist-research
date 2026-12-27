# Rang relatif : transfert de la direction à quatre actifs

Protocole préalable [da13336](https://github.com/goldaj/trame-chartist-research/commit/da133362339fd26b4cc7cff666a068bc27f5008a). 32 ajustements ; 16 archives natives et fractions de prix exactes, 362 TRAIN/365 TEST en2019, 727 TRAIN/731 TEST 2020/21. Fixtures égalités et échelle commune, double rejeu, parité BA et nombres de bascules BTC 2020/21 avec lot précédent : PASS. 

| Période | Actif | Bras | BA % | Borne basse Δ LAST pp | Changements |
|---|---|---|---:|---:|---:|
| 2019–2019 | BTC | LAST | 51.005 | 0.000 | 0 |
| 2019–2019 | BTC | RANK | 47.449 | -10.230 | 193 |
| 2019–2019 | BTC | LAST-RANK | 49.573 | -4.616 | 59 |
| 2019–2019 | BTC | LAST-LAG-RANK | 47.596 | -8.113 | 128 |
| 2019–2019 | ETH | LAST | 56.510 | 0.000 | 0 |
| 2019–2019 | ETH | RANK | 52.954 | -7.668 | 117 |
| 2019–2019 | ETH | LAST-RANK | 54.855 | -5.070 | 55 |
| 2019–2019 | ETH | LAST-LAG-RANK | 55.640 | -4.099 | 61 |
| 2019–2019 | XRP | LAST | 58.100 | 0.000 | 0 |
| 2019–2019 | XRP | RANK | 43.846 | -21.271 | 222 |
| 2019–2019 | XRP | LAST-RANK | 51.078 | -12.030 | 122 |
| 2019–2019 | XRP | LAST-LAG-RANK | 55.370 | -5.229 | 45 |
| 2019–2019 | LTC | LAST | 53.709 | 0.000 | 0 |
| 2019–2019 | LTC | RANK | 48.483 | -8.752 | 123 |
| 2019–2019 | LTC | LAST-RANK | 52.440 | -3.653 | 46 |
| 2019–2019 | LTC | LAST-LAG-RANK | 53.709 | 0.000 | 0 |
| 2020–2021 | BTC | LAST | 57.362 | 0.000 | 0 |
| 2020–2021 | BTC | RANK | 54.175 | -7.833 | 342 |
| 2020–2021 | BTC | LAST-RANK | 57.950 | -2.882 | 172 |
| 2020–2021 | BTC | LAST-LAG-RANK | 54.580 | -6.828 | 260 |
| 2020–2021 | ETH | LAST | 55.271 | 0.000 | 0 |
| 2020–2021 | ETH | RANK | 51.733 | -6.433 | 248 |
| 2020–2021 | ETH | LAST-RANK | 52.450 | -4.721 | 96 |
| 2020–2021 | ETH | LAST-LAG-RANK | 55.271 | 0.000 | 0 |
| 2020–2021 | XRP | LAST | 56.684 | 0.000 | 0 |
| 2020–2021 | XRP | RANK | 51.913 | -8.811 | 446 |
| 2020–2021 | XRP | LAST-RANK | 56.684 | 0.000 | 0 |
| 2020–2021 | XRP | LAST-LAG-RANK | 56.684 | 0.000 | 0 |
| 2020–2021 | LTC | LAST | 53.245 | 0.000 | 0 |
| 2020–2021 | LTC | RANK | 51.494 | -5.535 | 324 |
| 2020–2021 | LTC | LAST-RANK | 53.245 | 0.000 | 0 |
| 2020–2021 | LTC | LAST-LAG-RANK | 50.267 | -4.535 | 66 |

Le petit avantage brut de BTC LAST-RANK 2020/21 (57,950 contre57,362 %, borne−2,882) est **le seul cas sur les huit paires actif/période où LAST-RANK dépasse LAST**. En 2019 BTC49,573 vs51,005 %. Sur 2020/21 ETH52,450 vs55,271 %, XRP et LTC exactement leurs LAST respectifs. Le rang seul est défavorable à chaque actif et période, le témoin retardé n'apporte aucun dépassement. Ni autre actif, ni autre période ne reproduit le gain. Ne pas choisir un nouveau rang ou sous-lot sur ces dates. 

Le classement relatif reste une représentation cohérente, mais aucune preuve de pouvoir de prévision directionnelle supplémentaire. TWIN non apparié, réserve fermée, aucune promotion. `python runner.py <6 dossiers natifs>` avec agrégats seulement.
