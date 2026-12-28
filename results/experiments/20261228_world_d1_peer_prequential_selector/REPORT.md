# Routeur préquentiel des pairs, objectif prochain signe

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/7892191f4ed68baaba1f9bc0d7f15aa352337869/results/experiments/20261228_world_d1_peer_prequential_selector/PROTOCOL.md). 16 archives natives SHA256 examinées, 178 cibles calibrage janvier–juin2018, 184 cibles sélection fixe juillet–décembre2018 ; tables figées, aucun refit. Quatre fixtures de causalité, dominance, classe absente et égalité passées. 20 ajustements de tables, 80 évaluations/rejeux (10×4×2) ; 365 et731 jours de DEV. Les résultats vrais mûris servent seulement au choix ROLL30.

| Actif / fenêtre | LAST | COUNT | STATIC | ROLL30 | AGREE30 | ROUND | Oracle 3 pairs (non causal) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,005 % | 49,674 % | 50,805 % | 51,370 % | 50,556 % | 55,525 % |
| BTC 2020–21 | 57,362 % | 57,362 % | 58,223 % | 57,429 % | 58,434 % | 55,952 % | 61,866 % |
| ETH 2019 | 56,510 % | 53,396 % | 55,844 % | 55,619 % | 54,962 % | 53,708 % | 71,343 % |
| ETH 2020–21 | 55,271 % | 57,591 % | 56,597 % | 55,907 % | 56,735 % | 56,459 % | 69,669 % |
| XRP 2019 | 58,100 % | 56,267 % | 56,787 % | 56,554 % | 57,474 % | 57,059 % | 71,448 % |
| XRP 2020–21 | 56,684 % | 55,998 % | 57,087 % | 57,945 % | 56,761 % | 55,391 % | 67,816 % |
| LTC 2019 | 53,709 % | 53,311 % | 55,233 % | 55,495 % | 53,604 % | 53,003 % | 62,057 % |
| LTC 2020–21 | 53,245 % | 54,096 % | 52,557 % | 52,184 % | 54,324 % | 53,022 % | 60,051 % |

**BTC récent :** AGREE30 obtient 58,434 % contre COUNT/LAST57,362 %, 13 réparations de baisse, 7 dégradations de hausse, 6 bonnes réponses nettes, borne descriptive +0,027 point. Il choisit un expert différent de STATIC sur425 jours et change d'identité59 fois, mais ne change que20 décisions vs COUNT. Vs STATIC58,223 %, +5 bonnes réponses nettes mais borne −1,229 point. ROLL30 fondé sur la qualité récente des prévisions fait 57,429 % (−2 bonnes réponses nettes vs COUNT). Deux des trois experts ont exactement la décision LAST dans les deux fenêtres ; oracle récent61,866 %, pas une stratégie. En 2019 AGREE30 51,370 % vs COUNT51,005, borne−1,359 ; la petite borne positive récente ne constitue pas un transfert robuste.

COUNT n'a pas le calibrage des anciennes tables : le résultat descriptif même période de COUNT entraîné 2018–19 est 59,011 %, à ne pas traiter comme appariement à TWIN ou comparaison confirmatoire. ETH COUNT57,591 % récent contre LAST55,271 %, borne +0,042 point ; ROLL30 XRP57,945 % contre COUNT55,998 mais borne −0,186 point. LTC ROLL30 positif localement en2019 vs COUNT mais non contre LAST et ne se transporte pas. Ne pas sélectionner après les tests. Aucun 60 % confirmé ni promotion, réserve fermée. 

[Code](run.py) · [Métriques](metrics.json), sans tables ajustées, vecteurs par jour ou prix. Rejeu avec six répertoires natifs D1 BTC2018/19, BTC2020/21, ETH2018/19, ETH2020/21, XRP, LTC.
