# Transport du flux de rang frontal — WORLD D1

**Verdict : non promu.** [Protocole gelé avant calcul](https://github.com/goldaj/trame-chartist-research/tree/a8882c076f7431d7bc17d6e05f42b8b2ad56f386/results/experiments/20261230_world_rank_boundary_flux). 64 nouveaux scores, 24 rejeux (parité BA 24/24 du [parent](../20261230_world_extreme_day_overlap/REPORT.md)). L'identité de rang des extrémités est vraie, mais la différence actif/pairs ne donne pas une meilleure décision. Seize SHA vérifiés, 148 TRAIN, 365/731 dates par actif, Bitstamp 2018–21 seulement.

## BTC récent (2020–21)

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT (pp) | Soutien /731 | R/D vs LAST | Plafond libre % | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT | 57,365 | — | — | — | — | — | — |
| RES-Q | 57,362 | 0,000 | -2,303 | 731 | 0/0 | 57,362 | 57,362 |
| OWN-FLUX | 57,362 | 0,000 | -2,303 | 447 | 0/0 | 57,362 | 57,362 |
| PEER-FLUX | 53,578 | -6,497 | -6,236 | 516 | 63/90 | 57,362 | 57,362 |
| DIFF-FLUX | 55,195 | -4,651 | -5,049 | 641 | 70/73 | 58,606 | 57,362 |
| RES-FLUX | 53,057 | -7,508 | -7,223 | 587 | 65/94 | 57,362 | 57,362 |
| JOINT | 54,702 | -4,674 | -5,156 | 240 | 35/47 | 58,894 | 57,362 |
| SIGNED-DIFF | 54,344 | -5,616 | -5,329 | 702 | 46/79 | 57,886 | 57,362 |
| DIFF-ROT | 55,517 | -4,248 | -4,569 | 580 | 62/72 | 58,079 | 57,362 |
| DIFF-LAG7 | 54,801 | -4,527 | -5,643 | 435 | 39/67 | 58,443 | 57,650 |

OWN-FLUX exact LAST sur 447 cas soutenus, sans aucune bascule. 463 codes de flux actif/pairs différents. DIFF-FLUX non nul sur 596 origines, cinq cases 47/250/135/256/43 ; 70 réparations et 73 dommages, entièrement séparés entre classe 1 et classe 0. Le plafond libre 58,606 % reste à 57,362 % après soutien. JOINT ne soutient que 240 cas, et son plafond soutenu est identique à LAST. Le témoin retardé relève légèrement le plafond soutenu (57,650 %) mais pas la décision.

## Transport

| Actif/fenêtre | LAST | COUNT | RES-Q | OWN-FLUX | PEER-FLUX | DIFF-FLUX | RES-FLUX | JOINT | SIGNED-DIFF | DIFF-ROT | DIFF-LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 51,005 | 51,005 | 49,527 | 52,903 | 47,366 | 50,093 | 51,817 | 52,834 | 49,989 |
| BTC 2020–21 | 57,362 | 57,365 | 57,362 | 57,362 | 53,578 | 55,195 | 53,057 | 54,702 | 54,344 | 55,517 | 54,801 |
| ETH 2019 | 56,510 | 52,652 | 53,818 | 55,697 | 57,217 | 56,019 | 54,502 | 58,360 | 49,995 | 49,015 | 52,043 |
| ETH 2020–21 | 55,271 | 57,356 | 52,546 | 52,881 | 55,601 | 54,872 | 54,898 | 53,794 | 49,536 | 49,703 | 52,383 |
| XRP 2019 | 58,100 | 56,267 | 50,558 | 51,946 | 54,193 | 55,158 | 53,205 | 52,443 | 53,363 | 55,015 | 55,626 |
| XRP 2020–21 | 56,684 | 55,998 | 49,312 | 51,372 | 53,081 | 54,521 | 57,104 | 52,071 | 54,567 | 52,450 | 51,588 |
| LTC 2019 | 53,709 | 54,557 | 53,498 | 55,841 | 55,781 | 52,703 | 52,995 | 54,992 | 53,709 | 51,944 | 47,703 |
| LTC 2020–21 | 53,245 | 51,372 | 52,735 | 49,059 | 51,687 | 51,563 | 53,556 | 52,553 | 53,245 | 54,298 | 52,648 |

4/64 alias décisionnels LAST ; 0/64 borne positive LAST, 3/64 COUNT, 0 les deux, 0 BA ≥60 %. Maximum BA ETH 2019 JOINT 58,360 %, plafond libre 62,810 % et soutenu 61,350 % sur 219/365. Le plafond conditionnel ne choisit pas les bonnes classes causales. XRP 2019 RES-FLUX cap 60,264 % soutenu sur 215/365, réel 53,205 %. Aucun transport stable de l'amélioration. CUT 55,308 % H1 et TWIN 56,317 % J1 descriptifs uniquement (vecteurs exacts non appariés).

## Reproduction

6 561 fixtures de paires ternaires de 4, conservation de variation de concordance signée, rangs d'entrée/sortie, symétries, échelle et antisymétrie ; 188 préfixes recalculés sans suffixe. 16 SHA, calendrier UTC et OHLC validés. Deux exécutions indépendantes identiques bit à bit : 3,877 s et 3,299 s, Python 3.12.16 / NumPy 2.3.5, 1 CPU, timeout 60 s ; SHA-256 de sortie indentée `60eb5bfc36e64f353d81293e66b709ff539fa74ed665f0b19e0e3706560bfd92`. JSON publié reprend agrégats, sérialisation différente. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Aucun prix ou résultat individuel publié, aucune ouverture de réserve 2022–26, aucun ordre, compte ou conclusion financière. Ne pas retuner.
