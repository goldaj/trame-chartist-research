# Réapprendre les triplets ordinaux à chaque clôture (J+1)

**Aucun progrès confirmé contre les références.** 60/60 BA parent reproduites, 96 nouveaux scores ; 0/72 modes actualisés avec une borne strictement positive simultanément contre LAST et COUNT8 parent. Le seul résultat doublement positif sur 96 est COUNT8 FROZEN-TC 2015 (aucun apprentissage en TEST), donc ni la nouvelle grammaire ni l'actualisation. 17/72 bornes positives contre le propre gel TRAIN+CAL, ce qui indique seulement une amélioration relative sur ces fenêtres exploratoires. Aucune BA ≥60 %.

## Protocole

[Préenregistrement](PREREGISTRATION.md). Les six fenêtres précédentes sont exploratoires. Au moment où l'on prédit le prochain signe, le vrai signe précédent est connu : les tables utilisent seulement les cibles datées strictement avant la cible courante. Mode FROZEN-TC (TRAIN+CAL), EXPAND (ajout d'une vérité à chaque clôture), ROLL180 (dernières 180 vérités), DELAY7 (même fenêtre retardée de six observations supplémentaires, dernière réponse utilisée datée de sept jours avant la cible). Le décodeur est le même lissage des fréquences par classe ; support minimal de cinq observations de chacune des classes pour PARITY/JOINT, repli sur LAST réestimé avec les mêmes données. Pas de seuil ajusté ; LAST et COUNT8 parent restent ceux de TRAIN seul. Le tableau compare également au LAST du même mode pour isoler l'effet du code et celui de l'actualisation. Aucun enchaînement de prédictions en entrée, aucune donnée future, réserve fermée. Bootstrap circulaire 30 jours/1000, borne unilatérale 5 % non corrigée de multiplicité.

78125 fixtures, 116 tests de préfixe du code, 120 tests préfixe et 120 perturbations des labels courant/futurs aux coupures, histogrammes exacts, deux replays V8 12.398s et 12.275s identiques, FNV-1a 64 3f31b27fe04ad359. [Code](run.js) · [Agrégats](results.json), aucune sortie individuelle.

## Diagnostic

- 2015 : COUNT8 gel TRAIN+CAL 56,571 %, b+5,547 LAST et +0,294 COUNT8 parent. EXPAND 56,721 % mais b−1,893 vs COUNT8 parent et−3,090 contre son propre gel ; le gain nominal ne valide donc pas le feedback.
- Récent PARITY : FROZEN-TC 53,592 %, EXPAND 56,405 % (160 changements vs gel,91R69D,b−0,460). Face à LAST 57,362 %, 98R90D mais b−3,851 et 3R/83D en classe0 contre95R/7D en classe1. La hausse de BA masque une asymétrie prononcée. ROLL180 54,365 %, DELAY7 53,185 %, aucune borne robuste.
- JOINT récent EXPAND 54,926 % contre gel 53,498 %, 24 modifications (17R7D, b+0,456 contre ce gel), mais contre LAST b−6,059 et contre COUNT8−1,780. ROLL180 support403/731, 51,843 %, DELAY7 401/731, 53,020 %. Tous les modes LAST récents sont exactement le même LAST parent. L'amélioration du modèle ordinal en feedback ne dépasse pas le modèle simple.
- Le seuil de prévision est lié à des fréquences de classes, pas un score de rentabilité. Les modes récents n'apportent pas non plus de gain robuste en 2019. Ne pas choisir le mode par maximum sur TEST.

| Fenêtre | Code | Mode | BA % | b LAST | b COUNT8 | b gel TC | b LAST même mode | Support | R/D vs LAST | Δ décisions vs parent |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | FROZEN-TC | 44,059 | 0,000 | -17,382 | 0,000 | 0,000 | 365/365 | 0/0 | 0 |
| 2015 | COUNT8 | FROZEN-TC | 56,571 | +5,547 | +0,294 | 0,000 | +5,547 | 365/365 | 146/102 | 9 |
| 2015 | PARITY | FROZEN-TC | 43,791 | -2,594 | -16,989 | 0,000 | -2,594 | 365/365 | 16/18 | 114 |
| 2015 | JOINT | FROZEN-TC | 47,232 | +0,116 | -13,603 | 0,000 | +0,116 | 365/365 | 43/32 | 120 |
| 2015 | LAST | EXPAND | 43,310 | -2,238 | -18,130 | -2,238 | 0,000 | 365/365 | 14/17 | 31 |
| 2015 | COUNT8 | EXPAND | 56,721 | +4,352 | -1,893 | -3,090 | +4,930 | 365/365 | 153/108 | 36 |
| 2015 | PARITY | EXPAND | 46,502 | -0,815 | -14,419 | +0,657 | -0,249 | 365/365 | 38/29 | 81 |
| 2015 | JOINT | EXPAND | 41,997 | -5,498 | -19,429 | -7,953 | -4,894 | 365/365 | 62/70 | 167 |
| 2015 | LAST | ROLL180 | 55,941 | +3,356 | -4,462 | +3,356 | 0,000 | 365/365 | 204/161 | 365 |
| 2015 | COUNT8 | ROLL180 | 53,880 | +2,807 | -3,986 | -5,788 | -6,082 | 365/365 | 153/118 | 68 |
| 2015 | PARITY | ROLL180 | 51,970 | +0,673 | -9,271 | +2,343 | -8,216 | 365/365 | 158/129 | 213 |
| 2015 | JOINT | ROLL180 | 53,366 | +2,729 | -7,142 | +0,050 | -6,271 | 230/365 | 166/132 | 217 |
| 2015 | LAST | DELAY7 | 55,941 | +3,356 | -4,462 | +3,356 | 0,000 | 365/365 | 204/161 | 365 |
| 2015 | COUNT8 | DELAY7 | 51,735 | +0,564 | -6,616 | -8,102 | -8,341 | 365/365 | 151/124 | 72 |
| 2015 | PARITY | DELAY7 | 52,768 | +1,852 | -8,616 | +3,479 | -7,806 | 365/365 | 160/128 | 212 |
| 2015 | JOINT | DELAY7 | 54,263 | +3,402 | -6,264 | +0,648 | -4,658 | 229/365 | 168/131 | 222 |
| 2016 | LAST | FROZEN-TC | 46,932 | 0,000 | -13,006 | 0,000 | 0,000 | 366/366 | 0/0 | 0 |
| 2016 | COUNT8 | FROZEN-TC | 55,256 | +2,628 | -1,198 | 0,000 | +2,628 | 366/366 | 126/99 | 13 |
| 2016 | PARITY | FROZEN-TC | 44,084 | -7,299 | -16,221 | 0,000 | -7,299 | 366/366 | 59/63 | 82 |
| 2016 | JOINT | FROZEN-TC | 45,339 | -6,007 | -14,341 | 0,000 | -6,007 | 366/366 | 71/86 | 100 |
| 2016 | LAST | EXPAND | 51,026 | -0,099 | -9,301 | -0,099 | 0,000 | 366/366 | 95/83 | 178 |
| 2016 | COUNT8 | EXPAND | 55,256 | +2,628 | -1,198 | 0,000 | -1,693 | 366/366 | 126/99 | 13 |
| 2016 | PARITY | EXPAND | 50,879 | -0,135 | -8,822 | +2,542 | -5,071 | 366/366 | 75/56 | 167 |
| 2016 | JOINT | EXPAND | 51,795 | +0,799 | -8,882 | +1,503 | -4,651 | 366/366 | 80/62 | 85 |
| 2016 | LAST | ROLL180 | 50,952 | -1,329 | -9,432 | -1,329 | 0,000 | 366/366 | 148/137 | 285 |
| 2016 | COUNT8 | ROLL180 | 50,888 | -1,381 | -7,570 | -7,570 | -5,964 | 366/366 | 114/105 | 111 |
| 2016 | PARITY | ROLL180 | 53,810 | +2,064 | -6,360 | +3,823 | -1,107 | 327/366 | 129/106 | 247 |
| 2016 | JOINT | ROLL180 | 52,793 | +0,089 | -7,242 | +1,538 | -2,312 | 221/366 | 126/109 | 200 |
| 2016 | LAST | DELAY7 | 50,641 | -1,494 | -9,583 | -1,494 | 0,000 | 366/366 | 147/138 | 285 |
| 2016 | COUNT8 | DELAY7 | 50,989 | -1,737 | -8,952 | -9,262 | -6,241 | 366/366 | 114/107 | 113 |
| 2016 | PARITY | DELAY7 | 53,333 | +1,459 | -6,877 | +3,855 | -0,289 | 328/366 | 126/105 | 243 |
| 2016 | JOINT | DELAY7 | 51,996 | +0,071 | -8,606 | +0,410 | -2,155 | 218/366 | 129/115 | 207 |
| 2017 | LAST | FROZEN-TC | 46,597 | -12,337 | -7,243 | 0,000 | 0,000 | 365/365 | 164/201 | 365 |
| 2017 | COUNT8 | FROZEN-TC | 49,180 | -10,027 | 0,000 | 0,000 | -3,029 | 365/365 | 99/115 | 0 |
| 2017 | PARITY | FROZEN-TC | 50,990 | -7,143 | -2,842 | 0,000 | -0,782 | 365/365 | 57/74 | 153 |
| 2017 | JOINT | FROZEN-TC | 52,052 | -5,831 | -3,755 | 0,000 | +0,263 | 365/365 | 98/102 | 183 |
| 2017 | LAST | EXPAND | 48,317 | -9,739 | -6,296 | -0,885 | 0,000 | 365/365 | 146/176 | 322 |
| 2017 | COUNT8 | EXPAND | 49,379 | -9,653 | -0,684 | -0,684 | -5,084 | 365/365 | 94/111 | 9 |
| 2017 | PARITY | EXPAND | 49,594 | -9,801 | -4,195 | -4,041 | -5,373 | 365/365 | 70/87 | 179 |
| 2017 | JOINT | EXPAND | 53,816 | -3,649 | -1,220 | -1,357 | +0,415 | 365/365 | 83/91 | 157 |
| 2017 | LAST | ROLL180 | 49,270 | -7,610 | -6,521 | -2,673 | 0,000 | 365/365 | 62/86 | 148 |
| 2017 | COUNT8 | ROLL180 | 54,264 | -3,666 | -0,215 | -0,215 | -0,228 | 365/365 | 81/74 | 179 |
| 2017 | PARITY | ROLL180 | 50,498 | -7,302 | -4,286 | -4,115 | -4,972 | 330/365 | 71/92 | 211 |
| 2017 | JOINT | ROLL180 | 50,637 | -6,564 | -4,872 | -5,822 | -1,670 | 168/365 | 62/81 | 162 |
| 2017 | LAST | DELAY7 | 49,731 | -7,192 | -6,106 | -2,044 | 0,000 | 365/365 | 66/88 | 154 |
| 2017 | COUNT8 | DELAY7 | 52,897 | -5,175 | -2,180 | -2,180 | -1,983 | 365/365 | 78/76 | 192 |
| 2017 | PARITY | DELAY7 | 52,187 | -6,171 | -2,624 | -3,248 | -3,724 | 326/365 | 76/92 | 220 |
| 2017 | JOINT | DELAY7 | 52,127 | -5,192 | -3,273 | -4,378 | -1,517 | 158/365 | 63/76 | 170 |
| 2018 | LAST | FROZEN-TC | 44,368 | -17,693 | -11,998 | 0,000 | 0,000 | 365/365 | 162/203 | 365 |
| 2018 | COUNT8 | FROZEN-TC | 50,620 | -8,739 | -2,888 | 0,000 | +1,518 | 365/365 | 48/65 | 34 |
| 2018 | PARITY | FROZEN-TC | 48,317 | -12,273 | -7,191 | 0,000 | +0,441 | 365/365 | 99/125 | 0 |
| 2018 | JOINT | FROZEN-TC | 47,584 | -13,250 | -7,784 | 0,000 | -1,156 | 365/365 | 72/101 | 44 |
| 2018 | LAST | EXPAND | 50,140 | -10,316 | -6,402 | -1,078 | 0,000 | 365/365 | 61/81 | 142 |
| 2018 | COUNT8 | EXPAND | 53,218 | -5,998 | +0,535 | +0,332 | -1,738 | 365/365 | 40/48 | 9 |
| 2018 | PARITY | EXPAND | 49,075 | -10,536 | -7,203 | -2,098 | -5,263 | 365/365 | 80/104 | 52 |
| 2018 | JOINT | EXPAND | 44,885 | -14,144 | -10,599 | -5,747 | -10,578 | 365/365 | 60/99 | 54 |
| 2018 | LAST | ROLL180 | 52,053 | -6,878 | -3,212 | +1,624 | 0,000 | 365/365 | 60/73 | 133 |
| 2018 | COUNT8 | ROLL180 | 51,051 | -9,277 | -5,170 | -4,803 | -6,113 | 365/365 | 79/96 | 184 |
| 2018 | PARITY | ROLL180 | 49,697 | -9,201 | -6,450 | -4,901 | -6,044 | 355/365 | 56/78 | 246 |
| 2018 | JOINT | ROLL180 | 48,943 | -9,707 | -6,269 | -4,068 | -5,777 | 247/365 | 71/96 | 158 |
| 2018 | LAST | DELAY7 | 52,053 | -6,708 | -3,208 | +1,641 | 0,000 | 365/365 | 63/76 | 139 |
| 2018 | COUNT8 | DELAY7 | 51,900 | -9,605 | -4,972 | -4,317 | -5,772 | 365/365 | 82/96 | 181 |
| 2018 | PARITY | DELAY7 | 49,955 | -8,510 | -5,679 | -3,814 | -5,158 | 357/365 | 56/77 | 241 |
| 2018 | JOINT | DELAY7 | 48,416 | -11,142 | -7,640 | -5,471 | -6,898 | 244/365 | 70/97 | 162 |
| 2019 | LAST | FROZEN-TC | 51,005 | -7,022 | -3,554 | 0,000 | 0,000 | 365/365 | 186/179 | 365 |
| 2019 | COUNT8 | FROZEN-TC | 50,506 | -5,614 | -2,001 | 0,000 | -4,483 | 365/365 | 134/129 | 34 |
| 2019 | PARITY | FROZEN-TC | 48,497 | -5,121 | -6,306 | 0,000 | -8,707 | 365/365 | 93/94 | 33 |
| 2019 | JOINT | FROZEN-TC | 45,671 | -10,072 | -10,003 | 0,000 | -11,618 | 365/365 | 101/113 | 88 |
| 2019 | LAST | EXPAND | 51,005 | -7,022 | -3,554 | 0,000 | 0,000 | 365/365 | 186/179 | 365 |
| 2019 | COUNT8 | EXPAND | 50,506 | -5,614 | -2,001 | 0,000 | -4,483 | 365/365 | 134/129 | 34 |
| 2019 | PARITY | EXPAND | 48,482 | -7,686 | -6,684 | -5,162 | -7,953 | 365/365 | 120/120 | 134 |
| 2019 | JOINT | EXPAND | 47,715 | -8,807 | -7,858 | -1,860 | -8,723 | 365/365 | 118/123 | 135 |
| 2019 | LAST | ROLL180 | 49,575 | -6,611 | -5,613 | -6,480 | 0,000 | 365/365 | 109/108 | 217 |
| 2019 | COUNT8 | ROLL180 | 47,166 | -9,150 | -8,111 | -8,652 | -7,222 | 365/365 | 113/120 | 156 |
| 2019 | PARITY | ROLL180 | 48,212 | -7,158 | -6,781 | -5,207 | -4,135 | 346/365 | 115/119 | 190 |
| 2019 | JOINT | ROLL180 | 48,179 | -7,348 | -7,013 | -4,152 | -5,392 | 210/365 | 94/98 | 218 |
| 2019 | LAST | DELAY7 | 49,525 | -6,293 | -6,218 | -7,044 | 0,000 | 365/365 | 109/108 | 217 |
| 2019 | COUNT8 | DELAY7 | 45,836 | -10,292 | -9,023 | -9,878 | -8,281 | 365/365 | 113/125 | 167 |
| 2019 | PARITY | DELAY7 | 49,043 | -6,319 | -5,625 | -4,174 | -3,562 | 344/365 | 120/121 | 193 |
| 2019 | JOINT | DELAY7 | 48,711 | -6,224 | -6,581 | -4,310 | -4,948 | 205/365 | 95/97 | 220 |
| 2020–21 | LAST | FROZEN-TC | 57,362 | 0,000 | +1,056 | 0,000 | 0,000 | 731/731 | 0/0 | 0 |
| 2020–21 | COUNT8 | FROZEN-TC | 53,069 | -7,757 | -0,397 | 0,000 | -7,757 | 731/731 | 97/130 | 5 |
| 2020–21 | PARITY | FROZEN-TC | 53,592 | -8,649 | -3,739 | 0,000 | -8,649 | 731/731 | 167/181 | 237 |
| 2020–21 | JOINT | FROZEN-TC | 53,498 | -7,671 | -3,103 | 0,000 | -7,671 | 731/731 | 88/109 | 246 |
| 2020–21 | LAST | EXPAND | 57,362 | 0,000 | +1,056 | 0,000 | 0,000 | 731/731 | 0/0 | 0 |
| 2020–21 | COUNT8 | EXPAND | 53,069 | -7,757 | -0,397 | 0,000 | -7,757 | 731/731 | 97/130 | 5 |
| 2020–21 | PARITY | EXPAND | 56,405 | -3,851 | +0,137 | -0,460 | -3,851 | 731/731 | 98/90 | 219 |
| 2020–21 | JOINT | EXPAND | 54,926 | -6,059 | -1,780 | +0,456 | -6,059 | 731/731 | 89/100 | 238 |
| 2020–21 | LAST | ROLL180 | 57,362 | 0,000 | +1,056 | 0,000 | 0,000 | 731/731 | 0/0 | 0 |
| 2020–21 | COUNT8 | ROLL180 | 51,953 | -8,464 | -4,880 | -5,021 | -8,464 | 731/731 | 69/106 | 327 |
| 2020–21 | PARITY | ROLL180 | 54,365 | -5,475 | -2,111 | -3,073 | -5,475 | 711/731 | 73/91 | 295 |
| 2020–21 | JOINT | ROLL180 | 51,843 | -8,242 | -4,007 | -4,672 | -8,242 | 403/731 | 43/84 | 270 |
| 2020–21 | LAST | DELAY7 | 57,362 | 0,000 | +1,056 | 0,000 | 0,000 | 731/731 | 0/0 | 0 |
| 2020–21 | COUNT8 | DELAY7 | 51,347 | -8,885 | -5,478 | -5,506 | -8,885 | 731/731 | 65/108 | 323 |
| 2020–21 | PARITY | DELAY7 | 53,185 | -6,950 | -3,916 | -3,967 | -6,950 | 705/731 | 60/87 | 308 |
| 2020–21 | JOINT | DELAY7 | 53,020 | -6,964 | -3,386 | -4,437 | -6,964 | 401/731 | 41/74 | 280 |
