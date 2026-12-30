# WORLD J1 — La variation relative de part du corps ne se transporte pas

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats compacts](metrics.json). Gel préalable `76e642db28411be65d6079f7b21ae9c9e75e2d9a`. 376/376 BA parent exactes, 48 nouveaux scores, 424 scores/rejeux ; 16 SHA, 25 bougies synthétiques, 6 561 mots de changements (2 592/3 348/3 924 distinctions brutes sous rotation), 188 préfixes. Deux exécutions identiques (16,800 s et 16,497 s), SHA256 du JSON complet `00ae73ed4643607fd2cdd08754bcfa0058500190ed4649ad8659c9e92925e6a0`. L'agrégat compact conserve toutes les BA parent et toutes les mesures des 48 nouveaux scores ; le code reproduit la sortie complète. Source quotidienne D1, pas des observations intrajournalières malgré la formulation du protocole.

| Actif | Fenêtre | Bras | BA % | Borne absolue % | R/D vs LAST | Borne vs LAST (pp) | Borne vs COUNT (pp) | Cap support % |
|---|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | BODY-SHARE-DRIFT | 50,825 | 47,198 | 28/27 | -3,139 | -4,852 | 53,143 |
| BTC | 2019 | BODY-SHARE-DRIFT-ROT | 48,595 | 45,453 | 33/42 | -6,895 | -7,768 | 55,560 |
| BTC | 2019 | BODY-SHARE-ALIGN | 50,905 | 46,587 | 10/11 | -1,338 | -3,487 | 52,772 |
| BTC | 2019 | BODY-SHARE-ALIGN-ROT | 51,005 | 46,501 | 0/0 | 0,000 | -3,619 | 52,086 |
| BTC | 2019 | BODY-SHARE-HALF | 49,479 | 44,558 | 24/28 | -4,984 | -6,838 | 51,618 |
| BTC | 2019 | BODY-SHARE-HALF-ROT | 51,504 | 47,973 | 42/40 | -4,058 | -5,226 | 53,432 |
| BTC | 2020–21 | BODY-SHARE-DRIFT | 57,892 | 54,415 | 58/45 | -1,556 | -2,391 | 57,892 |
| BTC | 2020–21 | BODY-SHARE-DRIFT-ROT | 53,890 | 50,793 | 73/102 | -6,385 | -6,320 | 57,362 |
| BTC | 2020–21 | BODY-SHARE-ALIGN | 56,801 | 53,564 | 13/20 | -1,412 | -2,887 | 57,362 |
| BTC | 2020–21 | BODY-SHARE-ALIGN-ROT | 57,362 | 53,972 | 0/0 | 0,000 | -2,303 | 57,589 |
| BTC | 2020–21 | BODY-SHARE-HALF | 56,286 | 53,139 | 50/49 | -3,260 | -3,848 | 57,362 |
| BTC | 2020–21 | BODY-SHARE-HALF-ROT | 54,883 | 51,761 | 68/85 | -4,882 | -5,318 | 57,362 |
| ETH | 2019 | BODY-SHARE-DRIFT | 51,738 | 48,551 | 56/75 | -8,991 | -4,893 | 57,204 |
| ETH | 2019 | BODY-SHARE-DRIFT-ROT | 56,510 | 52,893 | 0/0 | 0,000 | 0,528 | 56,726 |
| ETH | 2019 | BODY-SHARE-ALIGN | 54,356 | 50,385 | 23/29 | -4,418 | -3,030 | 56,510 |
| ETH | 2019 | BODY-SHARE-ALIGN-ROT | 52,845 | 49,165 | 25/39 | -6,493 | -4,482 | 57,861 |
| ETH | 2019 | BODY-SHARE-HALF | 51,757 | 49,000 | 79/98 | -8,812 | -5,008 | 59,195 |
| ETH | 2019 | BODY-SHARE-HALF-ROT | 50,768 | 47,490 | 75/97 | -11,122 | -6,124 | 56,510 |
| ETH | 2020–21 | BODY-SHARE-DRIFT | 48,515 | 45,607 | 111/152 | -9,591 | -11,804 | 55,271 |
| ETH | 2020–21 | BODY-SHARE-DRIFT-ROT | 55,271 | 52,822 | 0/0 | 0,000 | -4,131 | 55,496 |
| ETH | 2020–21 | BODY-SHARE-ALIGN | 54,496 | 52,110 | 26/38 | -2,265 | -5,255 | 55,271 |
| ETH | 2020–21 | BODY-SHARE-ALIGN-ROT | 52,385 | 50,153 | 96/105 | -5,521 | -7,579 | 55,271 |
| ETH | 2020–21 | BODY-SHARE-HALF | 52,344 | 49,552 | 174/182 | -6,501 | -8,814 | 55,271 |
| ETH | 2020–21 | BODY-SHARE-HALF-ROT | 49,443 | 46,964 | 169/195 | -9,508 | -11,023 | 55,891 |
| XRP | 2019 | BODY-SHARE-DRIFT | 58,100 | 54,790 | 0/0 | 0,000 | -1,278 | 59,653 |
| XRP | 2019 | BODY-SHARE-DRIFT-ROT | 58,100 | 54,790 | 0/0 | 0,000 | -1,278 | 59,012 |
| XRP | 2019 | BODY-SHARE-ALIGN | 56,101 | 51,991 | 15/25 | -3,749 | -3,380 | 58,100 |
| XRP | 2019 | BODY-SHARE-ALIGN-ROT | 54,879 | 51,787 | 32/45 | -6,327 | -6,137 | 59,118 |
| XRP | 2019 | BODY-SHARE-HALF | 55,302 | 50,571 | 21/35 | -6,062 | -5,197 | 58,884 |
| XRP | 2019 | BODY-SHARE-HALF-ROT | 55,000 | 52,227 | 13/27 | -5,602 | -4,783 | 62,722 |
| XRP | 2020–21 | BODY-SHARE-DRIFT | 56,684 | 53,555 | 0/0 | 0,000 | -1,261 | 56,684 |
| XRP | 2020–21 | BODY-SHARE-DRIFT-ROT | 56,684 | 53,555 | 0/0 | 0,000 | -1,261 | 57,223 |
| XRP | 2020–21 | BODY-SHARE-ALIGN | 53,651 | 50,252 | 37/54 | -5,246 | -4,625 | 56,684 |
| XRP | 2020–21 | BODY-SHARE-ALIGN-ROT | 54,406 | 50,982 | 82/94 | -4,716 | -4,653 | 56,684 |
| XRP | 2020–21 | BODY-SHARE-HALF | 54,228 | 51,186 | 56/67 | -4,560 | -4,411 | 57,292 |
| XRP | 2020–21 | BODY-SHARE-HALF-ROT | 54,085 | 51,265 | 37/51 | -3,846 | -4,013 | 56,684 |
| LTC | 2019 | BODY-SHARE-DRIFT | 54,212 | 50,165 | 31/30 | -2,871 | -4,013 | 56,419 |
| LTC | 2019 | BODY-SHARE-DRIFT-ROT | 54,677 | 51,619 | 21/18 | -2,147 | -3,197 | 54,677 |
| LTC | 2019 | BODY-SHARE-ALIGN | 53,709 | 50,436 | 0/0 | 0,000 | -3,429 | 54,429 |
| LTC | 2019 | BODY-SHARE-ALIGN-ROT | 50,886 | 48,168 | 46/56 | -7,108 | -6,712 | 53,709 |
| LTC | 2019 | BODY-SHARE-HALF | 49,092 | 44,263 | 39/56 | -8,575 | -9,407 | 53,709 |
| LTC | 2019 | BODY-SHARE-HALF-ROT | 53,303 | 49,977 | 18/20 | -2,640 | -4,485 | 55,563 |
| LTC | 2020–21 | BODY-SHARE-DRIFT | 53,294 | 50,689 | 91/81 | -2,610 | -1,532 | 53,294 |
| LTC | 2020–21 | BODY-SHARE-DRIFT-ROT | 52,035 | 49,224 | 41/45 | -2,901 | -2,214 | 53,245 |
| LTC | 2020–21 | BODY-SHARE-ALIGN | 53,245 | 50,347 | 0/0 | 0,000 | -0,458 | 53,748 |
| LTC | 2020–21 | BODY-SHARE-ALIGN-ROT | 51,553 | 48,404 | 109/121 | -5,315 | -3,367 | 53,655 |
| LTC | 2020–21 | BODY-SHARE-HALF | 51,587 | 48,799 | 104/113 | -4,878 | -4,055 | 53,765 |
| LTC | 2020–21 | BODY-SHARE-HALF-ROT | 51,433 | 48,414 | 33/42 | -3,697 | -3,212 | 53,245 |

BTC 2020–21 : **DRIFT 57,892 % contre LAST 57,362 %, COUNT 57,365 %**. 58 réparations toutes de classe1 et 45 dégradations toutes de classe0, soit 13 corrections brutes nettes mais seulement +0,530 point équilibré. Borne −1,556 pp LAST, −2,391 COUNT ; +1,055 sur rotation (53,890 %). Le plafond sous support TRAIN égale le score réel 57,892 %, avec 480/731 cas supportés. En 2019, 50,825 % contre LAST51,005 % et COUNT51,651 %, bornes négatives : l'avantage de la forme ne se transporte pas. ALIGN récent56,801 %, HALF56,286 %, tous deux sous témoins ; la rotation ALIGN est exactement LAST. En ETH et LTC, pas de signal similaire ; chez XRP DRIFT (réel et rotation) reproduit LAST aux deux fenêtres.

Max BA 58,100 % (XRP BODY-SHARE-DRIFT-ROT, 2019, éventuellement alias LAST), max cap 62,722 % (XRP BODY-SHARE-HALF-ROT, 2019, réel 55,000 %), non causal. 0/48 bornes positives LAST, 1 COUNT, 0 les deux, 10 alias LAST, aucune BA ≥60. Le plafond >60 d'un témoin XRP ne valide pas ses décisions. TWIN gelé descriptif56,317% non apparié. Réserve fermée ; aucun candidat retenu.
