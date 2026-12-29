# Graphe de centralité d'accord historique des pairs

Préenregistrement `a5ec7fbff69366cc35d94b25eb5c9afb8941388b`. 16/16 SHA natifs,40/40 BA parent exactes (LAST, PEER-SIGN, COUNT, RANGE-POS, BODY-POS), 4 396 fixtures, 188 préfixes, deux replays exacts 4,488 / 4,382 s, SHA-256 JSON brut `21280fdcb0b519b259625d3a63c3917c6b6fe3e5f6ce9f4820cb55fc1a38642e`. TRAIN148, deux périodes de 365/731 dates par actif, causalité vérifiée. Rejeu `python run.py trame-j1-bitstamp-source.EogYfw trame-d1-btc-later.6M00oh trame-d1-eth-source.yZZk39 trame-d1-eth-later.NMAzZ5 trame-j1-xrp/daily trame-j1-ltc/daily`. Aucun prix ou vecteur de prédictions publié.

Le graphe non dirigé des trois pairs porte sur les accords de signe sept jours avant la bougie qui vote. Centrer le vote par 4×COUNT montre que les poids ne sont pas un synonyme de compte : 2 448 des 4 096 couples de fixtures à trois jours d'ordres diffèrent, avec 11/13 codes réalisables observés ; invariance au complément simultané des signes des trois historiques et à leur permutation simultanée. Le contrôle ROT change justement l'association poids/pair. CENT-DEGREE-SIGN désigne le **nombre de degrés au-dessus de leur moyenne**, non un signe de prix supplémentaire.

## Scores équilibrés (%)

|Actif et période|LAST|PEER-SIGN|COUNT|RANGE-POS|BODY-POS|CENTRAL|CENT-INVERSE|CENT-ROT|CENT-LAG7|CENT-ONLY|CENT-DEGREE-SIGN|CENT-MAJ|CENT-MIN|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|BTC 2019|51,005|52,368|51,651|52,717|53,032|53,148|53,131|52,732|51,851|53,531|52,801|51,005|51,005|
|BTC 2020–21|57,362|56,740|57,365|58,793|59,335|57,267|57,420|56,366|56,547|57,904|51,105|57,362|57,362|
|ETH 2019|56,510|52,593|52,652|54,747|56,363|53,767|53,611|54,570|54,736|55,139|53,531|56,608|52,728|
|ETH 2020–21|55,271|57,646|57,356|56,031|57,164|55,644|56,777|55,686|55,990|56,237|51,597|57,344|57,302|
|XRP 2019|58,100|56,267|56,267|55,897|56,199|55,701|56,946|57,549|56,780|55,445|45,913|56,026|57,677|
|XRP 2020–21|56,684|55,998|55,998|54,861|54,731|54,620|55,277|55,663|55,105|55,977|45,839|57,291|56,689|
|LTC 2019|53,709|54,332|54,557|54,782|53,649|56,411|56,396|57,515|53,964|55,105|50,916|52,808|55,233|
|LTC 2020–21|53,245|51,973|51,372|53,970|52,936|53,149|53,310|51,814|53,667|51,669|49,833|53,470|53,464|

|Actif et période|CENTRAL vs COUNT : code différent|vs RANGE/BODY|vs inverse/rotation/retard|Codes TRAIN CENTRAL|Origines inédites|Borne CENTRAL vs LAST (pp)|
|---|---:|---|---|---:|---:|---:|
|BTC 2019|80/365|84/83|80/57/78|20|7|-1,795|
|BTC 2020–21|153/731|161/167|153/129/159|20|26|-3,364|
|ETH 2019|103/365|93/101|103/86/87|19|10|-7,338|
|ETH 2020–21|175/731|169/166|175/145/157|19|23|-2,070|
|XRP 2019|86/365|88/90|86/77/78|20|12|-6,259|
|XRP 2020–21|152/731|159/154|152/128/154|20|23|-5,179|
|LTC 2019|97/365|89/99|97/81/80|16|34|-0,847|
|LTC 2020–21|165/731|186/174|165/144/159|16|49|-2,453|

BTC CENTRAL récent57,267 % vs LAST57,362 (68R75D, borne−3,364 pp), CENT-INVERSE57,420, CENT-ONLY57,904 (81R80D, borne−2,914 vsLAST), sous BODY-POS59,335. CENT-MAJ et MIN sont **exactement LAST** dans les deux lots BTC. Le nombre de degrés seuls chute à51,105 récent. ETH récent CENT-MAJ57,344 (borne+.104 vsLAST mais−1,902 vsCOUNT,−2,162 vsPEER), 2019 borne négative. XRP récent CENT-MAJ57,291 (borne+.553 vs RANGE,+.652 vs BODY mais−1,057 vsLAST). LTC2019 rotation57,515 (borne+.569 vsLAST, +.674 vsCOUNT) dépasse le graphe réel56,411, et récent rotation51,814 sous LAST53,245. Pas de preuve que le pair central est préférable au moins central ni à l'ordre détruit. Aucun gain transporté et aucune promotion.

104 scores, 40 replays et 64 nouveaux, mêmes dates et ressources. Les scores des actifs ne sont pas indépendants. TWIN gelé56,317 % descriptif seulement ; pas de rapprochement à ses vecteurs indisponibles. Réserve 2022–2026 fermée. Ne pas retuner la longueur de centralité sur ces lots.
