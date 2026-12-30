# J+1 — semi-variation multi-actifs : transfert de tables et rang des pairs

[Protocole avant calcul](PROTOCOL.md), révision `04c095f296372cce6ad1e63e12badbaac3260fdb` · [Code](run.py) · [Agrégats](metrics.json). 16/16 BA LAST/COUNT parent vérifiées par reconstruction du delta agrégé, 96 nouveaux scores et 16 replays. 16 SHA d'entrée vérifiées, 148 dates TRAIN, 1 314 fixtures (1 250 de semi-variation et 64 de DATE/rangs), 188 contrôles de préfixe, deux exécutions identiques 2,896/3,609 s : SHA256 `e7ac98398055705045a9992bb48214fbf90f47e3b2e88103debab0d3fffffc86` du JSON rendu par le script. Réserve fermée, aucun prix ou décision unitaire publié.

| Actif / période | LAST | COUNT | Q natif | Q match | Q date | Q shift | Q-HALF natif | H match | H date | H shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,651 % | 47,880 % | 47,668 % | 50,903 % | 51,821 % | 51,005 % | 49,474 % | 52,667 % | 54,246 % |
| BTC 2020–21 | 57,362 % | 57,365 % | 49,793 % | 48,901 % | 57,301 % | 52,529 % | 57,362 % | 54,886 % | 51,806 % | 48,760 % |
| ETH 2019 | 56,510 % | 52,652 % | 51,807 % | 54,824 % | 54,824 % | 50,780 % | 54,003 % | 54,110 % | 54,276 % | 55,560 % |
| ETH 2020–21 | 55,271 % | 57,356 % | 51,666 % | 54,582 % | 54,582 % | 46,539 % | 54,109 % | 53,309 % | 50,657 % | 48,833 % |
| XRP 2019 | 58,100 % | 56,267 % | 58,092 % | 53,982 % | 53,514 % | 50,814 % | 58,100 % | 53,906 % | 54,012 % | 53,937 % |
| XRP 2020–21 | 56,684 % | 55,998 % | 53,352 % | 55,459 % | 53,644 % | 48,477 % | 56,684 % | 55,448 % | 54,174 % | 52,473 % |
| LTC 2019 | 53,709 % | 54,557 % | 49,159 % | 50,518 % | 51,734 % | 48,251 % | 53,348 % | 51,254 % | 50,511 % | 52,628 % |
| LTC 2020–21 | 53,245 % | 51,372 % | 49,077 % | 49,854 % | 50,874 % | 48,217 % | 53,430 % | 50,606 % | 50,588 % | 48,898 % |

Dans les huit fenêtres, les quatre lectures PEER-Q, PEER-L, PEER-ROT, PEER-LAG7 sont **32/32 exactement LAST en décisions** (zéro R/D), malgré 230/365 ou 481/731 origines soutenues. Les rangs de poids ne constituent pas une nouvelle proposition directionnelle sur ce corpus et cet apprentissage. Q-HALF natif est exact LAST dans quatre fenêtres, dont BTC 2019 et récent ; faible support, 74/365 puis189/731.

BTC 2020–21 : Q-DATE monte à **57,301 %**, contre Q-NATIVE 49,793 et Q-MATCH 48,901 (borne appariée +3,158/+4,008 points ; vs SHIFT +0,711). Il reste sous LAST 57,362 % et COUNT 57,365 % (bornes −2,588/−2,647). 130 bascules par rapport à LAST, 59 R classe 0 et 71 D classe 1, toutes 1→0. La différence de BA est seulement −0,061 pp mais le changement de décisions est réel, contrairement aux lectures PEER. 731/731 soutenues, aucun repli sur le bras Q-DATE. 2019 : 50,903 % sous LAST 51,005, borne −2,157 ; aucun transport. Q-HALF-DATE élargit la couverture à550/731 mais tombe à51,806 %, 87R/124D et b−8,709 LAST. Les 148 dates d'apprentissage ne deviennent pas 444 dates indépendantes ; DATE pondère les observations par date-cellule et non la simple quantité de lignes.

Sur l'ensemble, **0/96 nouvelles lectures à borne positive face à LAST, 0/96 à 60 %**. Maximum 58,100 % XRP 2019, alias exact LAST (Q-NATIVE voisin à 58,092 %, sans borne positive). Aucun transfert validé, aucune promotion. Le transport des données de prix n'est pas le transport de l'information directionnelle. Ne pas choisir un mélange après lecture du test.
