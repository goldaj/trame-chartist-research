# Robustesse du décodeur d'âge aux suppressions TRAIN J+1

**Verdict : le certificat restaure une partie du score perdu au fit, mais ne restaure aucun gain robuste sur LAST.** Protocole avant score `01484775c25dd55fcd937cf23dca2a73a4d226bf`. CSV épinglé FNV vérifiée ; 65 536 mots exhaustifs, 18 comparaisons des comptes soustraits au refit explicite (3 familles ×6 fenêtres), 116 contrôles de préfixe, parité RAW. Deux replays identiques 12,87/12,16 s. 102 scores dont 30 reprises, 72 nouveaux. Aucun prix ni décision unitaire publié.

| Fenêtre | Famille | Mois TRAIN | Cellules observées | DAY | MONTH | BOTH |
|---|---|---:|---:|---:|---:|---:|
| 2015–2015 | ANY | 23 | 10 | 8 | 7 | 7 |
| 2015–2015 | UNIQUE | 23 | 10 | 9 | 9 | 9 |
| 2015–2015 | SHARED-ANY | 23 | 10 | 9 | 9 | 9 |
| 2015–2015 | SHARED-UNIQUE | 23 | 10 | 9 | 9 | 9 |
| 2016–2016 | ANY | 35 | 10 | 7 | 3 | 3 |
| 2016–2016 | UNIQUE | 35 | 10 | 8 | 3 | 3 |
| 2016–2016 | SHARED-ANY | 35 | 10 | 8 | 3 | 3 |
| 2016–2016 | SHARED-UNIQUE | 35 | 10 | 8 | 3 | 3 |
| 2017–2017 | ANY | 47 | 10 | 9 | 5 | 5 |
| 2017–2017 | UNIQUE | 47 | 10 | 8 | 5 | 5 |
| 2017–2017 | SHARED-ANY | 47 | 10 | 8 | 5 | 5 |
| 2017–2017 | SHARED-UNIQUE | 47 | 10 | 8 | 5 | 5 |
| 2018–2018 | ANY | 59 | 10 | 9 | 7 | 7 |
| 2018–2018 | UNIQUE | 59 | 10 | 8 | 6 | 6 |
| 2018–2018 | SHARED-ANY | 59 | 10 | 10 | 6 | 6 |
| 2018–2018 | SHARED-UNIQUE | 59 | 10 | 10 | 6 | 6 |
| 2019–2019 | ANY | 71 | 10 | 10 | 9 | 9 |
| 2019–2019 | UNIQUE | 71 | 10 | 9 | 6 | 6 |
| 2019–2019 | SHARED-ANY | 71 | 10 | 10 | 7 | 7 |
| 2019–2019 | SHARED-UNIQUE | 71 | 10 | 10 | 7 | 7 |
| 2020–2021 | ANY | 83 | 10 | 9 | 7 | 7 |
| 2020–2021 | UNIQUE | 83 | 10 | 9 | 7 | 7 |
| 2020–2021 | SHARED-ANY | 83 | 10 | 8 | 7 | 7 |
| 2020–2021 | SHARED-UNIQUE | 83 | 10 | 8 | 7 | 7 |

### Résultats appariés

2015–2015 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 46,818 | 36 | 26 | -0,939 | 0,000 | 0,000 |
| ANY-DAY | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| ANY-MONTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| ANY-BOTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| UNIQUE-RAW | 46,818 | 36 | 26 | -0,939 | 0,000 | 0,000 |
| UNIQUE-DAY | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| UNIQUE-MONTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| UNIQUE-BOTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-ANY-RAW | 46,818 | 36 | 26 | -0,939 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-ANY-MONTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-ANY-BOTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-UNIQUE-RAW | 46,818 | 36 | 26 | -0,939 | 0,000 | 0,000 |
| SHARED-UNIQUE-DAY | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-UNIQUE-MONTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |
| SHARED-UNIQUE-BOTH | 46,667 | 28 | 19 | -0,101 | -1,292 | 0,000 |

2016–2016 (366 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 46,932 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 50,247 | 46 | 39 | -1,492 | 0,000 | 0,000 |
| ANY-DAY | 50,247 | 31 | 24 | -0,341 | -2,121 | -2,184 |
| ANY-MONTH | 48,709 | 10 | 6 | -0,018 | -5,463 | 0,000 |
| ANY-BOTH | 48,709 | 10 | 6 | -0,018 | -5,463 | 0,000 |
| UNIQUE-RAW | 50,559 | 45 | 36 | -1,693 | 0,000 | -1,220 |
| UNIQUE-DAY | 51,456 | 38 | 28 | 0,073 | -0,592 | -0,251 |
| UNIQUE-MONTH | 48,709 | 10 | 6 | -0,018 | -6,206 | 0,000 |
| UNIQUE-BOTH | 48,709 | 10 | 6 | -0,018 | -6,206 | 0,000 |
| SHARED-ANY-RAW | 50,247 | 46 | 39 | -1,492 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 50,815 | 35 | 27 | -0,497 | -0,658 | 0,000 |
| SHARED-ANY-MONTH | 48,709 | 10 | 6 | -0,018 | -5,463 | 0,000 |
| SHARED-ANY-BOTH | 48,709 | 10 | 6 | -0,018 | -5,463 | 0,000 |
| SHARED-UNIQUE-RAW | 50,888 | 49 | 40 | -0,963 | 0,000 | -0,251 |
| SHARED-UNIQUE-DAY | 51,456 | 38 | 28 | 0,073 | -0,658 | -0,251 |
| SHARED-UNIQUE-MONTH | 48,709 | 10 | 6 | -0,018 | -6,210 | 0,000 |
| SHARED-UNIQUE-BOTH | 48,709 | 10 | 6 | -0,018 | -6,210 | 0,000 |

2017–2017 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 53,403 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 54,278 | 31 | 30 | -1,602 | 0,000 | -1,216 |
| ANY-DAY | 54,124 | 23 | 25 | -0,852 | -1,545 | -1,340 |
| ANY-MONTH | 53,079 | 12 | 19 | -2,111 | -3,636 | 0,000 |
| ANY-BOTH | 53,079 | 12 | 19 | -2,111 | -3,636 | 0,000 |
| UNIQUE-RAW | 49,614 | 83 | 78 | -6,771 | 0,000 | -7,403 |
| UNIQUE-DAY | 54,478 | 22 | 22 | -0,688 | 1,912 | 0,000 |
| UNIQUE-MONTH | 53,417 | 13 | 19 | -1,765 | 0,731 | 0,000 |
| UNIQUE-BOTH | 53,417 | 13 | 19 | -1,765 | 0,731 | 0,000 |
| SHARED-ANY-RAW | 54,124 | 23 | 25 | -0,852 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 54,140 | 21 | 22 | -1,008 | -1,387 | 0,000 |
| SHARED-ANY-MONTH | 53,079 | 12 | 19 | -2,111 | -2,643 | 0,000 |
| SHARED-ANY-BOTH | 53,079 | 12 | 19 | -2,111 | -2,643 | 0,000 |
| SHARED-UNIQUE-RAW | 54,462 | 24 | 25 | -0,527 | 0,000 | 0,000 |
| SHARED-UNIQUE-DAY | 54,478 | 22 | 22 | -0,688 | -1,387 | 0,000 |
| SHARED-UNIQUE-MONTH | 53,417 | 13 | 19 | -1,765 | -2,643 | 0,000 |
| SHARED-UNIQUE-BOTH | 53,417 | 13 | 19 | -1,765 | -2,643 | 0,000 |

2018–2018 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 55,632 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 51,287 | 63 | 81 | -7,764 | 0,000 | 0,000 |
| ANY-DAY | 51,287 | 63 | 81 | -7,764 | 0,000 | 0,000 |
| ANY-MONTH | 50,791 | 57 | 77 | -8,682 | -1,882 | 0,000 |
| ANY-BOTH | 50,791 | 57 | 77 | -8,682 | -1,882 | 0,000 |
| UNIQUE-RAW | 48,441 | 67 | 95 | -11,455 | 0,000 | -4,760 |
| UNIQUE-DAY | 51,008 | 62 | 81 | -7,933 | 0,814 | -0,829 |
| UNIQUE-MONTH | 50,512 | 56 | 77 | -8,836 | 0,050 | -0,829 |
| UNIQUE-BOTH | 50,512 | 56 | 77 | -8,836 | 0,050 | -0,829 |
| SHARED-ANY-RAW | 51,287 | 63 | 81 | -7,764 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 51,287 | 63 | 81 | -7,764 | 0,000 | 0,000 |
| SHARED-ANY-MONTH | 50,791 | 57 | 77 | -8,682 | -1,882 | 0,000 |
| SHARED-ANY-BOTH | 50,791 | 57 | 77 | -8,682 | -1,882 | 0,000 |
| SHARED-UNIQUE-RAW | 51,008 | 62 | 81 | -7,933 | 0,000 | -0,829 |
| SHARED-UNIQUE-DAY | 51,008 | 62 | 81 | -7,933 | 0,000 | -0,829 |
| SHARED-UNIQUE-MONTH | 50,512 | 56 | 77 | -8,836 | -1,882 | -0,829 |
| SHARED-UNIQUE-BOTH | 50,512 | 56 | 77 | -8,836 | -1,882 | -0,829 |

2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 48,995 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 48,846 | 30 | 30 | -2,877 | 0,000 | 0,000 |
| ANY-DAY | 48,846 | 30 | 30 | -2,877 | 0,000 | 0,000 |
| ANY-MONTH | 48,846 | 30 | 30 | -2,877 | 0,000 | -0,798 |
| ANY-BOTH | 48,846 | 30 | 30 | -2,877 | 0,000 | -0,798 |
| UNIQUE-RAW | 49,394 | 32 | 30 | -2,511 | 0,000 | 0,000 |
| UNIQUE-DAY | 49,378 | 31 | 29 | -2,492 | -0,563 | 0,000 |
| UNIQUE-MONTH | 48,246 | 14 | 17 | -3,371 | -2,865 | -2,662 |
| UNIQUE-BOTH | 48,246 | 14 | 17 | -3,371 | -2,865 | -2,662 |
| SHARED-ANY-RAW | 48,846 | 30 | 30 | -2,877 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 48,846 | 30 | 30 | -2,877 | 0,000 | 0,000 |
| SHARED-ANY-MONTH | 49,112 | 30 | 29 | -2,744 | 0,000 | 0,000 |
| SHARED-ANY-BOTH | 49,112 | 30 | 29 | -2,744 | 0,000 | 0,000 |
| SHARED-UNIQUE-RAW | 49,394 | 32 | 30 | -2,511 | 0,000 | 0,000 |
| SHARED-UNIQUE-DAY | 49,394 | 32 | 30 | -2,511 | 0,000 | 0,000 |
| SHARED-UNIQUE-MONTH | 49,378 | 31 | 29 | -2,492 | -0,563 | 0,000 |
| SHARED-UNIQUE-BOTH | 49,378 | 31 | 29 | -2,492 | -0,563 | 0,000 |

2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW (pp) | vs SHARED-ANY (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| ANY-RAW | 46,864 | 245 | 319 | -15,817 | 0,000 | -6,844 |
| ANY-DAY | 50,969 | 146 | 168 | -9,350 | 1,159 | 0,000 |
| ANY-MONTH | 52,026 | 143 | 156 | -8,557 | 2,433 | 0,000 |
| ANY-BOTH | 52,026 | 143 | 156 | -8,557 | 2,433 | 0,000 |
| UNIQUE-RAW | 50,595 | 149 | 173 | -9,751 | 0,000 | -1,226 |
| UNIQUE-DAY | 50,843 | 145 | 168 | -9,419 | -0,450 | -0,372 |
| UNIQUE-MONTH | 51,900 | 142 | 156 | -8,616 | 0,387 | -0,372 |
| UNIQUE-BOTH | 51,900 | 142 | 156 | -8,616 | 0,387 | -0,372 |
| SHARED-ANY-RAW | 50,969 | 146 | 168 | -9,350 | 0,000 | 0,000 |
| SHARED-ANY-DAY | 50,969 | 146 | 168 | -9,350 | 0,000 | 0,000 |
| SHARED-ANY-MONTH | 52,026 | 143 | 156 | -8,557 | 0,131 | 0,000 |
| SHARED-ANY-BOTH | 52,026 | 143 | 156 | -8,557 | 0,131 | 0,000 |
| SHARED-UNIQUE-RAW | 50,843 | 145 | 168 | -9,419 | 0,000 | -0,372 |
| SHARED-UNIQUE-DAY | 50,843 | 145 | 168 | -9,419 | 0,000 | -0,372 |
| SHARED-UNIQUE-MONTH | 51,900 | 142 | 156 | -8,616 | 0,131 | -0,372 |
| SHARED-UNIQUE-BOTH | 51,900 | 142 | 156 | -8,616 | 0,131 | -0,372 |

Sur toutes les familles et fenêtres, les cellules observées stables par mois sont aussi stables par jour (intersection = mois, constat empirique, non théorème général). En 2020/21, ANY-RAW 46,864 %, ANY-DAY 50,969 et ANY-MONTH/BOTH 52,026 %, soit 102 réparations retirées et 163 dégradations retirées par le retour au repère. Différence appariée vs RAW robuste (+5,162 pp, borne +2,433), mais LAST reste 57,362 %, borne −8,557 pp. SHARED-ANY-MONTH a les mêmes agrégats que ANY-MONTH et améliore SHARED-ANY-RAW de 1,057 pp (borne +0,131), toujours sous LAST. UNIQUE-MONTH 51,900 %. En 2017, UNIQUE-DAY (+4,864 pp vs brut, borne +1,912) ne gagne pas sur LAST. Le seul gain positif vs LAST à borne >0 dans ces contrôles est UNIQUE-DAY/SHARED-UNIQUE-DAY en 2016 (51,456 vs46,932, borne +0,073), non transporté. Le certificat est un contrôle TRAIN utile pour réduire l'instabilité, pas un routeur validé. TWIN gelé 56,317% non apparié. Réserve fermée ; aucun retunage ou promotion.
