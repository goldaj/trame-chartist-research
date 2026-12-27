# Compte des pairs : audit des changements, par année et support TRAIN

64 rejeux de parité : métriques et support identiques au lot 125. Pas de nouveau fit comptabilisé. Diagnostic sur les mêmes dates, réserve fermée, étude rétrospective non indépendante. COUNT est la combinaison bijective (majorité, unanimité) : ce n'est pas une nouvelle donnée, mais un raffinement du vote. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

| Cible | Année | n | LAST | COUNT | réparations/dégradations | changements |
|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51.005 % | 51.968 % | 10/7 | 17 |
| ETH | 2019 | 365 | 56.510 % | 53.396 % | 40/50 | 90 |
| XRP | 2019 | 365 | 58.100 % | 56.267 % | 42/44 | 86 |
| LTC | 2019 | 365 | 53.709 % | 53.086 % | 22/24 | 46 |
| BTC | 2020 | 366 | 59.651 % | 59.829 % | 2/2 | 4 |
| BTC | 2021 | 365 | 55.642 % | 58.478 % | 14/4 | 18 |
| ETH | 2020 | 366 | 55.730 % | 55.848 % | 9/7 | 16 |
| ETH | 2021 | 365 | 54.810 % | 55.163 % | 10/7 | 17 |
| XRP | 2020 | 366 | 58.814 % | 60.293 % | 30/25 | 55 |
| XRP | 2021 | 365 | 54.600 % | 53.717 % | 25/29 | 54 |
| LTC | 2020 | 366 | 55.844 % | 55.584 % | 37/39 | 76 |
| LTC | 2021 | 365 | 50.649 % | 47.466 % | 30/43 | 73 |

| Cible | Fenêtre | Cellules modifiant LAST | Support TRAIN min des cellules modifiées | Même direction dans les deux demi-TRAIN | borne Δ blocs7/30/90j (pp) |
|---|---|---:|---:|---:|---:|
| BTC | 2019 | 1 | 9 | 0 | -0.771 / -0.842 / -0.421 |
| ETH | 2019 | 4 | 9 | 2 | -7.426 / -6.873 / -5.312 |
| XRP | 2019 | 4 | 12 | 3 | -5.789 / -4.712 / -3.970 |
| LTC | 2019 | 3 | 5 | 1 | -3.164 / -2.519 / -1.902 |
| BTC | 2020–2021 | 1 | 26 | 1 | 0.607 / 0.670 / 0.652 |
| ETH | 2020–2021 | 1 | 36 | 1 | -1.001 / -0.734 / -0.631 |
| XRP | 2020–2021 | 3 | 25 | 0 | -2.270 / -1.841 / -1.165 |
| LTC | 2020–2021 | 4 | 18 | 1 | -4.123 / -3.697 / -3.259 |

**BTC : précis sur l'activation, prudent sur la généralisation.** LOT 2020/21 : 22 corrections, toutes parmi les 289 origines où les trois pairs sont haussiers, 16 réparations et 6 dégradations ; 2020 seulement 4 changements (2/2), BA 59,829 vs 59,651 %, 2021 18 changements (14/4), BA 58,478 vs 55,642 %. Gain concentré en 2021. Une cellule modifiée, support TRAIN nominal 26 exemples, même direction dans deux demi-TRAIN ; les trois bornes descriptives 7/30/90j restent positives (+0,607 / +0,670 / +0,652 pp). La stabilité de bloc ne rend pas les dates indépendantes ; support de 26 reste peu élevé et la direction commune des demi-TRAIN n'est pas une borne statistique.

2019 : 17 changements, tous sur unanimité haussière, 10/7, support nominal 9 TRAIN et 0/1 cellule stable dans les deux moitiés. Les trois bornes restent négatives. Deux fenêtres descriptives de gain, mais pas de réplication indépendante ni de performance ≥60 %. XRP 2020 seul 60,293 % brut, 2021 53,717 %, aucune stabilité au niveau des trois cellules modifiées sur 2020/21. ETH/LTC ne confirment pas gain. Aucune carte de décision ni label par cellule publié. Ne pas sélectionner après résultats une cellule ou un horizon, ni modifier la règle ; conserver pour futur test indépendant seulement si nouvelles données autorisées.
