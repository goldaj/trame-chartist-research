# Vote multi-actifs de l'ordre des excursions J+1

[Protocole préalable](PROTOCOL.md), `6254b5f2c137904b7ffe17e93d6adce7d2b44393`. 64 ajustements, 256 fixtures, 5 812 mots individuels vérifiés sur quatre actifs, invariance REL=1. Deux fenêtres, support et cible communs au sein de chaque ligne.

| Actif / TEST | TRAIN/TEST | LAST | COUNT | PEER-ORDER | PEER-DOM | COUNT-ORDER | OWN-ORDER | LAG-ORDER | REV-ORDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 355/365 | 51,005 % | 51,968 % | 52,965 % | 50,969 % | 52,135 % | 54,379 % | 51,372 % | 50,690 % |
| ETH 2019–2019 | 355/365 | 56,510 % | 53,396 % | 53,953 % | 54,368 % | 50,486 % | 53,856 % | 53,062 % | 54,022 % |
| XRP 2019–2019 | 355/365 | 58,100 % | 56,689 % | 57,119 % | 55,656 % | 58,861 % | 60,256 % | 56,825 % | 58,529 % |
| LTC 2019–2019 | 355/365 | 53,709 % | 53,724 % | 57,027 % | 54,077 % | 55,593 % | 54,339 % | 54,407 % | 54,242 % |
| BTC 2020–2021 | 720/731 | 57,362 % | 59,011 % | 59,026 % | 57,506 % | 57,543 % | 55,290 % | 50,513 % | 56,149 % |
| ETH 2020–2021 | 720/731 | 55,271 % | 55,506 % | 53,225 % | 54,592 % | 55,740 % | 56,142 % | 55,173 % | 50,451 % |
| XRP 2020–2021 | 720/731 | 56,684 % | 57,538 % | 57,038 % | 55,364 % | 56,252 % | 56,588 % | 55,182 % | 52,607 % |
| LTC 2020–2021 | 720/731 | 53,245 % | 51,533 % | 52,008 % | 50,621 % | 51,459 % | 50,221 % | 49,166 % | 52,517 % |

**Signal de complémentarité descriptive à examiner, pas de gain confirmé :** BTC 2020/21 PEER-ORDER 59,026 % contre COUNT 59,011 %, +0,016 point et borne −2,645 ; 135 décisions changées (réparations [61,1], dégradations [4,69] par classe 0/1). NLL équilibrée 0,676642 contre 0,689043. Par rapport à LAST, +1,664 point mais borne −1,316. PEER-ORDER 2019 dépasse COUNT nominalement de +0,996 point, borne −1,852. En 2020/21 le témoin LAG-ORDER est inférieur mais n'est pas le même état de base (COUNT vs LAST) ; la borne contre REV-ORDER est légèrement négative. Ne pas attribuer exclusivement le contraste au retard. JOINT COUNT-ORDER perd contre COUNT ; la fusion naïve n'exploite donc pas leur complémentarité. Le vote de pairs donne des symboles distincts (306/731 contre retard, 189 contre ordre renversé, 476 contre dominance).

XRP OWN-ORDER 60,256 % en 2019, borne +1,445 pp vs COUNT mais négative vs LAST, puis 56,588 % en 2020/21 ; pas de transport ni seuil strict 60 % confirmé. LTC PEER-ORDER 57,027 % 2019 avec borne positive vs COUNT/LAST, mais 52,008 % récent. Les cibles alternatives sont des contrôles, pas une sélection opportuniste. Une future étude diagnostique pourrait mesurer l'oracle apparié entre COUNT et PEER-ORDER, en séparant réparations par classe, période et états TRAIN ; ne pas sélectionner de routeur sur cette cohorte.

[Code](run.py) et [agrégats](metrics.json), deux sorties strictement identiques SHA-256 `3e4a389abc4b6fbd20666a00a3b8ef83af868dab8e5e18a350a1ee73365f6e8b`. Six répertoires sources dans l'ordre BTC 2018/19, BTC 2020/21, ETH mêmes années, XRP et LTC ; toutes empreintes contrôlées. TWIN gelé non apparié ; fenêtres historiques déjà explorées, aucune validation indépendante. Réserve fermée, aucun prix, poids, prévision individuelle ni ordre publié. Pas de promotion.
