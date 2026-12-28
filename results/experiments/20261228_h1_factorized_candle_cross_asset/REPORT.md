# Transport inter-actifs H+1 du token factorisé AVRP

[Protocole avant fit](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Gel](https://github.com/goldaj/trame-chartist-research/commit/4525d5e553e25ba975572786c2da33e51bd3b8eb)

24 SHA Bitstamp, 164 480 vérifications de normalisation et ordre de produit, fixture de duplication reproduite. 40 évaluations dont 8/8 BA BTC de référence égales à l'ancien lot. 8 726 origines BTC TRAIN2018, deux DEV exactes de 1 430 par actif ; TRAIN court natif et BTC court appariés par date (1 430) avant seconde fenêtre. Aucun prix, poids, prévision par cas ni réserve.

| Cible | DEV | TRAIN | LAST | NB-CANDLE | NB-ALL | TREE-ALL |
|---|---|---|---:|---:|---:|---:|
| BTC | août–sept. | BTC2018 | 55,122 | 54,925 | 54,894 | 55,001 |
| BTC | nov.–déc. | BTC2018 | 56,861 | 58,346 | 57,826 | 57,254 |
| LTC | août–sept. | BTC2018 | 55,009 | 54,437 | 55,422 | 54,653 |
| LTC | nov.–déc. | BTC2018 | 53,314 | 54,751 | 56,055 | 54,233 |
| LTC | nov.–déc. | NATIVE-AUGSEP | 53,314 | 54,461 | 55,185 | 53,990 |
| LTC | nov.–déc. | BTC-AUGSEP | 53,314 | 53,173 | 54,399 | 53,984 |
| ETH | août–sept. | BTC2018 | 57,510 | 55,883 | 55,786 | 55,841 |
| ETH | nov.–déc. | BTC2018 | 55,120 | 56,398 | 55,836 | 52,652 |
| ETH | nov.–déc. | NATIVE-AUGSEP | 55,120 | 55,358 | 54,723 | 55,371 |
| ETH | nov.–déc. | BTC-AUGSEP | 55,120 | 55,077 | 54,035 | 52,533 |

BA en %. **Signal de transfert partiel :** avec BTC2018, LTC nov.–déc. NB-CANDLE 54,751 % contre LAST 53,314 %, borne +0,149 pp, 77 réparations et 60 dégradations ; NB-ALL **56,055 %**, borne +1,178 pp, 109R/72H. ETH NB-CANDLE 56,398 % vs 55,120 %, borne −0,056 pp. BTC est déjà connu à 58,346 % NB-CANDLE (borne +0,226 pp). Il s'agit de la même fenêtre temporelle entre actifs corrélés ; août–septembre NB-CANDLE perd sur chacun d'eux, et NB-ALL LTC n'a pas de borne positive. Pas de généralisation chronologique démontrée.

Contrôle crucial : à durée et dates identiques, BTC-AUGSEP n'améliore pas le modèle natif sur la seconde fenêtre ; LTC NB-ALL externe-long a une borne −1,126 pp contre natif-court, ETH NB-CANDLE −0,256 pp. Ni la longueur seule ni le transfert d'actif ne sont isolés par le contraste long/court. Les NLL équilibrées peuvent s'améliorer (LTC NB-ALL 0,685485 vs 0,692712 LAST) sans valider le cap de 60. Les gains sont exploratoires sur une même époque, mais il est pertinent de tester les conditions de régime sur des données ultérieures indépendantes autorisées lorsque disponibles. Ne pas recaler les seuils sur cette fenêtre et ne pas ouvrir la réserve. Aucun 60 % confirmé.
