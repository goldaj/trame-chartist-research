# J+1 — la redistribution de l'activité du panel ne franchit pas le plafond

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), révision préalable `6e6c502733f3c769e1ba7036036f3cc3b0302370`. 24/24 BA du parent reproduites ; 72 nouveaux scores, 96 au total. 16 SHA, 256 grilles synthétiques et 188 vérifications de préfixes ; deux exécutions identiques (3,051/3,231 s) sous Python 3.12.16, NumPy 2.3.5, une CPU. SHA-256 du JSON produit `cc38ce0282503e2440055b117d8f0c7c9f6bd40571c9f4e2f92236747f7b92f5`. 148 origines TRAIN, 2019 et 2020–21 historiques, réserve fermée.

| Actif / période | LAST | COUNT | RES-Q | SHARE-DAY | SHARE-MED | SHARE-HALF | HHI-DAY | SHARE-HHI | BASEVOL-DAY | USDVOL-DAY | SHARE-LAG7 | SHARE-ROT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC 2019 | 51,005 % | 51,651 % | 51,005 % | 51,005 % | 48,757 % | 51,005 % | 50,403 % | 51,005 % | 51,005 % | 51,005 % | 51,005 % | 51,005 % |
| BTC 2020–21 | 57,362 % | 57,365 % | 57,362 % | 57,362 % | 55,487 % | 57,362 % | 53,857 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % |
| ETH 2019 | 56,510 % | 52,652 % | 53,818 % | 56,510 % | 52,187 % | 53,490 % | 52,001 % | 51,493 % | 56,510 % | 56,510 % | 53,093 % | 52,187 % |
| ETH 2020–21 | 55,271 % | 57,356 % | 52,546 % | 55,271 % | 52,000 % | 52,843 % | 53,216 % | 51,486 % | 55,271 % | 55,271 % | 51,025 % | 53,686 % |
| XRP 2019 | 58,100 % | 56,267 % | 50,558 % | 54,072 % | 58,100 % | 56,916 % | 44,879 % | 58,002 % | 54,178 % | 54,253 % | 58,100 % | 58,100 % |
| XRP 2020–21 | 56,684 % | 55,998 % | 49,312 % | 54,321 % | 56,684 % | 52,540 % | 49,844 % | 55,766 % | 53,377 % | 52,721 % | 56,684 % | 56,684 % |
| LTC 2019 | 53,709 % | 54,557 % | 53,498 % | 52,673 % | 53,709 % | 53,709 % | 48,679 % | 51,959 % | 52,973 % | 53,514 % | 51,276 % | 53,709 % |
| LTC 2020–21 | 53,245 % | 51,372 % | 52,735 % | 51,425 % | 53,245 % | 53,245 % | 51,399 % | 53,982 % | 51,432 % | 52,187 % | 52,690 % | 53,245 % |

**BTC récent.** SHARE-DAY, SHARE-HALF, SHARE-HHI, BASEVOL-DAY, USDVOL-DAY, SHARE-LAG7, SHARE-ROT : exactement LAST à 57,362 %, aucune décision nouvelle. SHARE-HHI modifie 591 codes par rapport à SHARE-DAY, supporte 630/731 origines, mais aucune direction ne change. SHARE-MED change 197 codes face à SHARE-DAY et 162 décisions face à LAST (67 réparations en classe 0, 95 dégradations en classe 1), BA 55,487 %, b−4,474 pp LAST et−5,188 COUNT. HHI-DAY 53,857 %, 62R/102D, b−6,006 LAST. Les neuf plafonds diagnostiques à cellule fixe, libres et soutenus, valent exactement LAST sur BTC récent. Il ne s'agit pas d'une borne générale sur toute grammaire dynamique.

**Transport.** Au mieux, XRP 2019 SHARE-HHI atteint 59,246 % d'oracle libre et soutenu, avec 257/365 origines soutenues ; réel 58,002 %, 11R/13D, b−2,439 pp face à LAST et−1,352 COUNT. Aucun oracle fixe à 60 % dans les 72 bras. LTC récent SHARE-HHI 53,982 % contre LAST 53,245 %, 31R/29D, b−0,860 LAST et−0,094 COUNT, et b−0,860 face au contraste inversé SHARE-ROT, qui est exactement LAST. En 2019 le même bras tombe à 51,959 %. Trois bornes positives COUNT dans ETH 2019, toutes exactement LAST.

**Bilan :** 32/72 alias décisionnels LAST, 0/72 bornes positives LAST, 0/72 positives simultanément LAST et COUNT, 0/72 scores ≥60 %. Conserver cet échec, ne pas retuner les seuils. Les parts sont des quantités relatives de quatre actifs sur un seul lieu d'échange et leur proxy multiplie par la clôture ; ni volume notionnel exact, ni ensemble du marché, ni flux net. Un changement de token n'implique pas un choix prédictif distinct. Aucune promotion.

## Reproduction
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > metrics.json`. Chaque répertoire doit contenir les millésimes JSON attendus (empreintes dans run.py) ; pas de prix, sorties individuelles ou modèle ajusté publiés. 
