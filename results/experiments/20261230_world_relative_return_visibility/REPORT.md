# WORLD D1 · Graphe relatif de visibilité des rendements

**Candidat exploratoire isolé, non promu.** RES-VIS atteint une BA nominale de **61,161 % sur XRP en 2019**, mais la borne absolue est 58,129 %, les bornes de gain contre les deux témoins restent négatives, et il descend à 53,088 % en 2020–21. C'est un résultat distinct sur une cible auxiliaire, pas l'objectif BTC.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_world_joint_two_read/REPORT.md). Préenregistrement `41c3cb191a53a4fc26bcccb0d05fc13ca3d81995`, code vérifié avant calcul. 24/24 BA LAST/COUNT/RES-Q exactes, 64 objets neufs dont témoins, 88 évaluations/rejeux ; 16 SHA, calendrier exact, 148 dates TRAIN, 6 561 mots synthétiques, 188 préfixes. Deux exécutions identiques bit à bit (4,361 / 4,320 s, SHA-256 `08881b9753baf8ea58717c0d7cae38b391b42d7107e9c38a74f8e6a61929fd34`, Python 3.12.16/NumPy 2.3.5, 1 CPU).

## BTC récent (2020–21)

| Bras | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Soutien /731 | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT | 57,365 | — | — | — | — |
| RES-Q | 57,362 | 0,000 | -2,303 | 731 | 57,362 |
| OWN-VIS | 54,732 | -4,732 | -5,192 | 632 | 57,362 |
| PEER-VIS | 55,557 | -3,762 | -4,068 | 616 | 57,362 |
| DIFF-VIS | 57,362 | 0,000 | -2,303 | 652 | 57,362 |
| RES-VIS | 56,731 | -2,710 | -3,815 | 693 | 58,076 |
| JOINT-VIS | 57,362 | 0,000 | -2,303 | 494 | 57,362 |
| EDGE-DIFF | 54,234 | -4,973 | -5,477 | 623 | 57,362 |
| VIS-ROT | 57,362 | 0,000 | -2,303 | 553 | 57,362 |
| VIS-LAG7 | 56,664 | -2,251 | -3,149 | 664 | 57,362 |

- DIFF-VIS, JOINT-VIS et VIS-ROT sont exact LAST sur le BTC récent ; les codes OWN-VIS et PEER-VIS diffèrent sur 236/731 origines. RES-VIS 56,731 %, 48 réparations et 54 dommages vs LAST, borne −2,710 pt, plafond soutenu 58,076 %. EDGE-DIFF BTC 2019 borne +0,390 LAST mais −1,684 COUNT ; BA 54,028 %, puis 54,234.
- **XRP 2019 RES-VIS** : 61,161 % contre LAST 58,100 % et COUNT 56,267 %. Borne absolue 58,129 % ; gain +3,062 pt LAST mais borne −1,115, gain +4,894 pt COUNT mais borne −0,195. 45 réparations contre 31 dommages (cl0 34R/6D, cl1 11R/25D), soutien 267/365, oracle soutenu exactement égal au score. Bornes contre OWN +4,682, PEER +0,838, ROT +1,812, LAG +0,568, mais DIFF −0,349. Sur 2020–21 la BA tombe à 53,088 % (borne absolue 50,532 %), LAST 56,684 %, borne du gain −5,906 pt ; oracle soutenu 56,684 %. Aucun transport ; ne pas sélectionner cet actif/année en fonction du résultat et ne pas retuner.
- 16/64 alias décisionnels LAST ; 1/64 borne positive LAST, 2/64 COUNT (tous deux alias), 0/64 positives contre les deux. 1/64 BA ≥60 %, uniquement XRP 2019 ; une seule capacité soutenue ≥60 %, identique à la BA de ce bras. Aucun objectif BTC atteint.

## Transport des BA (%)

| Actif | LAST | COUNT | RES-Q | OWN-VIS | PEER-VIS | DIFF-VIS | RES-VIS | JOINT-VIS | EDGE-DIFF | VIS-ROT | VIS-LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 51,005 | 52,602 | 51,240 | 51,005 | 50,407 | 51,005 | 54,028 | 51,005 | 47,513 |
| BTC 2020–21 | 57,362 | 57,365 | 57,362 | 54,732 | 55,557 | 57,362 | 56,731 | 57,362 | 54,234 | 57,362 | 56,664 |
| ETH 2019 | 56,510 | 52,652 | 53,818 | 51,580 | 54,765 | 56,510 | 55,208 | 56,510 | 55,764 | 52,140 | 52,306 |
| ETH 2020–21 | 55,271 | 57,356 | 52,546 | 55,330 | 56,627 | 55,271 | 52,575 | 55,271 | 54,803 | 51,927 | 54,872 |
| XRP 2019 | 58,100 | 56,267 | 50,558 | 52,662 | 55,769 | 57,119 | 61,161 | 58,100 | 58,258 | 55,264 | 56,388 |
| XRP 2020–21 | 56,684 | 55,998 | 49,312 | 54,265 | 55,442 | 54,529 | 53,088 | 56,684 | 53,809 | 55,051 | 54,986 |
| LTC 2019 | 53,709 | 54,557 | 53,498 | 56,051 | 55,495 | 53,709 | 50,218 | 53,709 | 47,785 | 50,571 | 50,511 |
| LTC 2020–21 | 53,245 | 51,372 | 52,735 | 53,780 | 53,728 | 53,245 | 47,419 | 53,245 | 49,501 | 51,675 | 53,167 |

Reproduction : `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Aucun prix ou ordre publié, réserve 2022–26 fermée. TWIN et CUT descriptifs sans vecteurs appariés. Ne pas retuner.
