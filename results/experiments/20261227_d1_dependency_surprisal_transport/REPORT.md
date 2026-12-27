# Surprise de dépendance monde J+1 : transport sur quatre actifs

[Protocole](PROTOCOL.md) épinglé `0feb1b969a82cdc8a519111fed85fa1e61e1a1ce`. 56 ajustements, deux sorties identiques (SHA-256 `6c244085af41ad48a56b9ef69b1251f7f11b9a7625cfe80e97936fae5a13c2ff`). 261 TRAIN/365 TEST 2019 puis626 TRAIN/731 TEST 2020/21, après burn-in100 observées. Archives Bitstamp BTC/ETH/XRP/LTC, pré2022 uniquement, SHA-256 contrôlés. Projection max47 cycles, erreur≤1e−10 ; préfixe invariant sous modification synthétique suffixe. Surprise au moment où le token est observé, pas en anticipant son résultat. 

| Cible/fenêtre | LAST | JOINT | MARG | DEP | BOTH | LAG | STATE |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 | 51,005 |
| ETH 2019 | 56,510 | 56,510 | 55,871 | 56,510 | 57,549 | 56,510 | 53,690 |
| XRP 2019 | 58,100 | 57,436 | 53,145 | 58,100 | 58,002 | 58,100 | 56,893 |
| LTC 2019 | 53,709 | 54,414 | 51,779 | 51,652 | 55,893 | 53,709 | 54,317 |
| BTC 2020/21 | 57,362 | 57,362 | 57,362 | 57,362 | 56,516 | 56,793 | 52,258 |
| ETH 2020/21 | 55,271 | 55,271 | 55,271 | 55,271 | 55,727 | 55,271 | 53,173 |
| XRP 2020/21 | 56,684 | 56,684 | 56,684 | 56,684 | 56,095 | 56,684 | 56,684 |
| LTC 2020/21 | 53,245 | 50,110 | 53,245 | 53,423 | 52,398 | 50,696 | 49,677 |

BA en %. **BTC 2020/21 :** surprise DEP/MARG discordantes431/731, DEP/LAG428/731, DEP haute370/731. Les trois bras JOINT/MARG/DEP exactement LAST57,362 %. BOTH56,516 (27 réparations/39 dommages, borne−2,480 pp), LAG56,793 %, STATE52,258 %. 2019 tous les bras identiques à LAST51,005 %. LTC BOTH2019 55,893 % vs53,709 (borne−0,818), puis52,398 vs53,245 ; ETH BOTH récent55,727 vs55,271 (borne−1,790), XRP aucun gain. Aucune borne positive contre LAST parmi les 8×6 raffinements. Le témoin STATE parfois plus faible ne valide pas les raffinements. NLL moyenne token en2020/21 2,00621 contre somme des marges2,75936, différence−0,75315 ; la dépendance observée demeure distincte, mais sa surprise ne fournit pas de correction directionnelle récurrente. Même constat qu'à H+1. Aucun retune de seuils, aucune promotion, TWIN non apparié, réserve fermée.

[Code](runner.py) · [Métriques](METRICS.json).