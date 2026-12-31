# GRAM J+1 — Réduction du mot avec barrières neutres

[Protocole](PROTOCOL.md) fixé au commit `49a017b095fcb6eb7f5f67f1cd5feaf48711ffdd` avant calcul. [Code](replay.js) · [Agrégats](metrics.json). 468/468 agrégats parents complets exacts, 36 nouveaux scores, 504 évaluations/rejeux. Deux reprises identiques 51.641/52.174s, FNV64 JSON `86d6587b57b9b589`. 6561 fixtures, 2512 où barrières empêchent une annulation globale, 1584/704/2428 distinctions de codes sous permutation de préfixe et 116 contrôles de préfixe. Aucun accès réserve.

| Période | Code | BA % | Borne absolue % | R/D vs LAST | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ PERM pp | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | BARRIER-EXCESS | 48,397 | 44,015 | 76/60 | -1,506 | -13,306 | -1,534 | 336/365 | 55,675 |
| 2015 | BARRIER-EXCESS-PERM | 44,009 | 39,945 | 9/9 | -1,248 | -17,699 | -10,250 | 359/365 | 55,991 |
| 2015 | BARRIER-LAST | 45,540 | 41,923 | 36/29 | -1,509 | -15,068 | -2,252 | 333/365 | 53,731 |
| 2015 | BARRIER-LAST-PERM | 45,321 | 41,419 | 12/8 | -1,181 | -15,452 | -2,942 | 322/365 | 53,964 |
| 2015 | BARRIER-SURVIVORS | 51,303 | 47,576 | 122/97 | 0,331 | -8,694 | -0,978 | 344/365 | 56,174 |
| 2015 | BARRIER-SURVIVORS-PERM | 47,046 | 43,601 | 52/44 | -0,773 | -13,287 | -9,572 | 342/365 | 54,496 |
| 2016 | BARRIER-EXCESS | 48,608 | 45,212 | 29/32 | -1,554 | -11,577 | 0,000 | 366/366 | 54,093 |
| 2016 | BARRIER-EXCESS-PERM | 45,577 | 42,055 | 2/7 | -2,532 | -14,341 | -6,345 | 361/366 | 55,220 |
| 2016 | BARRIER-LAST | 48,516 | 45,310 | 14/7 | -0,070 | -10,707 | -2,399 | 334/366 | 52,766 |
| 2016 | BARRIER-LAST-PERM | 49,240 | 46,427 | 16/7 | -0,000 | -10,163 | -0,996 | 334/366 | 52,601 |
| 2016 | BARRIER-SURVIVORS | 47,930 | 44,402 | 63/55 | -4,055 | -11,202 | -9,901 | 341/366 | 52,262 |
| 2016 | BARRIER-SURVIVORS-PERM | 50,705 | 46,586 | 45/43 | -0,439 | -9,195 | -3,513 | 341/366 | 51,758 |
| 2017 | BARRIER-EXCESS | 46,260 | 42,181 | 54/85 | -11,591 | -8,770 | -11,118 | 333/365 | 53,403 |
| 2017 | BARRIER-EXCESS-PERM | 50,227 | 46,297 | 49/46 | -7,088 | -4,495 | -3,045 | 344/365 | 54,000 |
| 2017 | BARRIER-LAST | 51,417 | 48,218 | 67/98 | -4,648 | -3,486 | -1,303 | 313/365 | 53,403 |
| 2017 | BARRIER-LAST-PERM | 48,902 | 45,915 | 108/128 | -8,479 | -5,042 | -6,413 | 312/365 | 53,403 |
| 2017 | BARRIER-SURVIVORS | 47,195 | 41,704 | 98/138 | -12,344 | -8,462 | -3,240 | 347/365 | 57,641 |
| 2017 | BARRIER-SURVIVORS-PERM | 43,972 | 39,968 | 74/114 | -13,866 | -9,794 | -9,862 | 347/365 | 56,794 |
| 2018 | BARRIER-EXCESS | 55,330 | 51,941 | 60/63 | -4,332 | -0,534 | 0,188 | 337/365 | 55,941 |
| 2018 | BARRIER-EXCESS-PERM | 51,084 | 47,930 | 34/49 | -8,018 | -3,801 | -8,351 | 345/365 | 55,632 |
| 2018 | BARRIER-LAST | 45,187 | 42,468 | 94/130 | -15,378 | -9,973 | -1,368 | 341/365 | 57,234 |
| 2018 | BARRIER-LAST-PERM | 44,886 | 42,219 | 91/128 | -15,188 | -10,188 | -1,912 | 338/365 | 57,503 |
| 2018 | BARRIER-SURVIVORS | 49,245 | 45,875 | 66/88 | -11,095 | -6,417 | -6,659 | 290/365 | 56,100 |
| 2018 | BARRIER-SURVIVORS-PERM | 51,526 | 47,933 | 86/101 | -8,324 | -4,068 | -2,361 | 336/365 | 56,207 |
| 2019 | BARRIER-EXCESS | 44,510 | 39,706 | 77/92 | -10,768 | -11,267 | -3,556 | 365/365 | 55,674 |
| 2019 | BARRIER-EXCESS-PERM | 44,011 | 39,691 | 78/95 | -10,700 | -11,705 | -4,342 | 351/365 | 56,439 |
| 2019 | BARRIER-LAST | 47,926 | 44,666 | 66/73 | -5,754 | -5,639 | -2,779 | 325/365 | 55,229 |
| 2019 | BARRIER-LAST-PERM | 49,139 | 46,075 | 67/70 | -4,010 | -4,557 | -0,266 | 334/365 | 54,415 |
| 2019 | BARRIER-SURVIVORS | 46,966 | 42,760 | 127/135 | -9,895 | -7,469 | -5,917 | 338/365 | 54,978 |
| 2019 | BARRIER-SURVIVORS-PERM | 46,849 | 43,325 | 67/76 | -5,948 | -8,272 | -6,360 | 350/365 | 53,151 |
| 2020–21 | BARRIER-EXCESS | 49,603 | 46,679 | 165/209 | -11,533 | -6,557 | -5,720 | 710/731 | 57,362 |
| 2020–21 | BARRIER-EXCESS-PERM | 52,440 | 49,620 | 133/147 | -7,942 | -3,559 | -0,079 | 712/731 | 57,362 |
| 2020–21 | BARRIER-LAST | 55,345 | 52,724 | 140/150 | -5,749 | -0,551 | 2,189 | 652/731 | 57,362 |
| 2020–21 | BARRIER-LAST-PERM | 50,704 | 48,053 | 194/255 | -11,560 | -6,301 | -7,410 | 656/731 | 57,362 |
| 2020–21 | BARRIER-SURVIVORS | 53,973 | 50,973 | 101/127 | -6,543 | -2,449 | 1,821 | 672/731 | 57,362 |
| 2020–21 | BARRIER-SURVIVORS-PERM | 48,528 | 45,918 | 185/252 | -13,188 | -8,526 | -8,974 | 689/731 | 57,362 |

## Lecture

- 2015 SURVIVORS 51,303 % vs LAST44,059 et COUNT55,274, 122R97D, borne +0,331 pp contre LAST mais −8,694 contre COUNT et −0,978 PERM. Pas de gain conjoint.
- 2018 EXCESS 55,330 % vs LAST55,632 et COUNT51,347, témoin PERM51,084, borne +0,188 pp contre PERM mais −4,332/−0,534 contre témoins locaux ; classe0 5R56D, classe1 55R7D, transfert récent 49,603 % (165R209D). La différence d'annulation ne révèle pas une direction transportable.
- 2020–21 meilleur LAST de barrière 55,345 % vs LAST57,362 COUNT52,992 PERM50,704, 140R150D (classe0 49/80, classe1 91/70) ; borne −5,749/−0,551/+2,189 pp. SURVIVORS 53,973 %, 101R127D, borne +1,821 contre PERM mais −6,543/−2,449 vs témoins. Tous plafonds doubles récents égaux à LAST, malgré 652–712 origines admissibles. Le code de barrières perd donc de l'information directionnelle utile malgré son mécanisme distinct.
- Maximum 55,345 % (BARRIER-LAST, 2020), plafond double maximum 57,641 % (BARRIER-SURVIVORS 2017, BA 47,195 %). 1/36 bornes positives LAST (tolérance numérique 10⁻¹²), 0/36 COUNT, aucune conjointe, 0 alias, zéro BA/plafond double ≥60 %. Pas de promotion ni réajustement sur ces dates.
