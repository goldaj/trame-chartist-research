# Transport leave-one-asset-out de l'aire rang prix-volume

[Protocole avant fit](PROTOCOL.md). 16 empreintes Bitstamp 2018–21, 59 049 fixtures, 27 votes, 40/40 BA natives exactement reproduites. 120 évaluations/replays, mêmes dates et origine sans accès à la réserve. Deux sorties identiques SHA-256 `e69235df4afe0031e056f82c7337e4c43c2c96af77763879bc46ad61c80f51ac`. NATIVE et SINGLE ont 359/724 observations TRAIN selon fenêtre, POOL-OTHER 1077/2172 dates répétées, pas des observations indépendantes. Les donneurs SINGLE sont fixés par cycle BTC→ETH→XRP→LTC→BTC. Aucun prix ou résultat par origine publié.

| Actif / fenêtre | COUNT natif | COUNT donneur | COUNT pool | COUNT-AREA natif | COUNT-AREA donneur | COUNT-AREA pool |
|---|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,968 | 49,294 | 49,690 | 52,548 | 50,657 | 49,160 |
| BTC 2020–21 | 59,011 | 57,071 | 58,719 | 55,548 | 54,846 | 58,015 |
| ETH 2019 | 53,396 | 52,593 | 53,532 | 53,719 | 54,825 | 55,766 |
| ETH 2020–21 | 55,506 | 58,684 | 57,828 | 55,740 | 56,694 | 56,169 |
| XRP 2019 | 56,267 | 56,689 | 56,689 | 56,440 | 52,300 | 54,698 |
| XRP 2020–21 | 57,538 | 56,381 | 57,591 | 55,564 | 57,082 | 55,789 |
| LTC 2019 | 53,086 | 53,949 | 53,086 | 52,643 | 53,221 | 53,904 |
| LTC 2020–21 | 51,533 | 54,109 | 53,656 | 54,254 | 51,859 | 53,378 |

## Décision

LTC 2020/21 : le gain COUNT-AREA reste propre au fit local (54,254 % vs COUNT 51,533 %, borne +1,272). À dates et tailles TRAIN identiques le donneur BTC donne COUNT-AREA51,859 % vs COUNT54,109 %, borne −5,067 ; avec pool 53,378 % vs COUNT53,656 %, borne −1,905. Le gain ne se transporte donc pas hors cible. COUNT-ASSOC pool fait 54,304 %, borne +0,886 contre son bras natif, mais borne −0,270 contre COUNT pool et −0,264 contre LAST natif. 

BTC 2020/21 : le pool COUNT-AREA58,015 % remonte le bras natif55,548 %, mais borne −0,081 contre ce bras et sous son COUNT58,719 %, borne −1,984. COUNT natif59,011 demeure supérieur. ETH COUNT entraîné seulement sur XRP atteint58,684 % vs natif55,506 %, +3,178 pp, borne +1,508 contre natif et +1,362 contre LAST natif ; sur 2019, 52,593 % vs 53,396 %, donc pas de transport temporel. L'aire externe ne le bat pas. Les époques traversées étant les mêmes, aucun effet indépendant supplémentaire ne peut être présumé.

Conclusion : transfert d'apprentissage parfois utile, mais pas de gain spécifique de l'aire hors cible ni de confirmation de 60 %. Ne pas sélectionner après résultats la source ni le pool. TWIN non apparié, aucun candidat promu. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_D1 LTC_D1`. [Métriques](metrics.json).
