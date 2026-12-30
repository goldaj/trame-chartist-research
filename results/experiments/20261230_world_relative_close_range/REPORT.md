# WORLD — position relative de clôture et amplitude

**Conclusion exploratoire : piste écartée.** [Protocole](PROTOCOL.md) et [code](run.py) gelés dans 970ff7f644eccaa4af56784db08db044afa2b666 avant calcul. [Agrégats](results.json) : 232/232 scores BA du parent reproduits exactement ; 48 nouveaux scores, 280 scores/rejeux au total (35 bras × 4 actifs × 2 fenêtres). Deux exécutions identiques (14,439 s et 11,877 s, Python 3.12.16 / NumPy 2.3.5, 1 thread), SHA-256 du JSON : `e0b1dac0412b3172a1ab1bf41894c8064e24fdcdbbccc56561ea8cb1f922d35c`. 16 SHA d'entrée contrôlés, 148 dates TRAIN, 188 préfixes causaux identiques, 6 561 nouvelles fixtures ternaires ; 3 240 / 5 544 / 6 272 cas distinguent les statistiques de leur rotation avant discrétisation. Variations de code et support ne garantissent pas des décisions utiles.

| BTC | 2019 BA % | 2020–21 BA % | support récent /731 | borne Δ LAST récente (pp) |
|---|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | — | — |
| COUNT | 51,651 | 57,365 | — | — |
| LOC-EXCESS | 49,125 | 52,432 | 609 | −8,367 |
| LOC-EXCESS-ROT | 46,933 | 55,144 | 552 | −4,297 |
| LOC-WIDE | 51,971 | 55,667 | 624 | −3,970 |
| LOC-WIDE-ROT | 51,005 | 57,362 | 681 | 0 |
| LOC-RANGE | 52,966 | 52,827 | 491 | −7,526 |
| LOC-RANGE-ROT | 47,181 | 56,290 | 620 | −2,726 |

LOC-WIDE change 127 décisions récentes (63 réparations / 64 dégradations), mais la classe 0 perd 64 décisions sans réparation, la classe 1 en gagne 63 sans dégradation. Borne contre COUNT −4,695 pp. LOC-EXCESS 106 R / 147 D (classe 0 : 61 R / 52 D ; classe 1 : 45 R / 95 D) ; le plafond soutenu récent maximal est 57,643 %. LOC-RANGE 2019 dépasse sa rotation (borne +1,239 pp), mais pas LAST ni COUNT ; récent inférieur au contrôle rotatif (borne −7,153 pp). Deux alias exacts LAST correspondent à LOC-WIDE-ROT BTC, pas une amélioration.

**Panel complet** : maximum 58,477 % sur XRP LOC-EXCESS 2019, support 280/365 ; plafond non causal 59,962 %, bornes Δ LAST −0,943 pp, COUNT −0,809 pp et rotation −0,048 pp. En 2020–21, 54,329 % et plafond 56,684 %, bornes négatives. 0/48 borne positive LAST, 0/48 COUNT, 0/48 BA ou plafond soutenu ≥60 %. Aucune preuve de transfert économique, aucune promotion. Aucun prix, poids ou résultat individuel diffusé ; réserve 2022–26 fermée. Les 232 replays ne sont pas de nouvelles stratégies.

Reproduction : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > results.json`. Les six arguments désignent les dossiers locaux des réponses JSON annuelles Bitstamp déjà qualifiées, hashes contrôlés dans run.py. Aucun téléchargement supplémentaire. Comparateurs locaux, pas de réutilisation des vecteurs CUT/TWIN indisponibles.
