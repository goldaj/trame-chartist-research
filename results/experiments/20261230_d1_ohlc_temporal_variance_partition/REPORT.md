# Dispersion inter/intra des marques OHLC — J+1

[Protocole](PROTOCOL.md) pré-enregistré au commit fbcbb02d47b79e7ab70338db6b7af7cdaf7074b1. **Négatif pour l'objectif : TIME-GAP7 a une borne positive contre les deux témoins en 2019 mais ne se transporte pas.** La partition temporelle directe n'apporte aucune décision différente de LAST en 2020–21.

## Contrôles
400 fixtures exhaustives, 146 distinctions TIME/CROSS, 116 préfixes, 12/12 BA témoins parent exactement reproduites; deux calculs identiques (6.571 et 6.584 s), FNV64 JSON compact f4823adeb2c5387a. Source bornée 2012–21, pas de réserve. Reproduction `node run.js <CSV borné>` ; [agrégats](results.json). B/(B+2W) est le rapport exact des sommes de carrés pour des groupes de marques de même taille ; les quatre marques d'une bougie ne sont pas quatre échantillons indépendants du chemin réel. Les contrôles CROSS et SWAP ne sont pas des bougies nouvelles, seulement des partitions des mêmes valeurs. REV est une identité exacte, pas un témoin indépendant.

## Scores en %, bornes des différences en points
| Fenêtre | Bras | BA | Borne absolue | b vs LAST | b vs COUNT8 | Plafond dual | Appui dual |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — | — |
| 2015 | TIME | 44,059 | 39,983 | 0,000 | -17,382 | 55,941 | 365 |
| 2015 | BODY | 44,059 | 39,983 | 0,000 | -17,382 | 55,094 | 352 |
| 2015 | EXTREMES | 52,164 | 48,101 | 2,474 | -8,430 | 55,941 | 365 |
| 2015 | CROSS | 43,593 | 39,759 | -1,737 | -17,349 | 56,739 | 348 |
| 2015 | OC-HL | 44,059 | 39,983 | 0,000 | -17,382 | 55,941 | 365 |
| 2015 | SWAP | 44,407 | 40,759 | -0,765 | -16,749 | 55,409 | 345 |
| 2015 | TIME-LAG1 | 44,059 | 39,983 | 0,000 | -17,382 | 55,941 | 365 |
| 2015 | TIME-LAG7 | 44,059 | 39,983 | 0,000 | -17,382 | 55,941 | 365 |
| 2015 | TIME-GAP7 | 46,203 | 42,480 | -1,146 | -14,911 | 58,117 | 365 |
| 2015 | TIME-REV | 44,059 | 39,983 | 0,000 | -17,382 | 55,941 | 365 |
| 2016 | LAST | 46,932 | — | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — | — |
| 2016 | TIME | 46,932 | 43,282 | 0,000 | -13,006 | 54,982 | 366 |
| 2016 | BODY | 50,678 | 47,194 | 0,583 | -7,853 | 54,826 | 348 |
| 2016 | EXTREMES | 46,896 | 44,515 | -3,619 | -11,750 | 54,167 | 366 |
| 2016 | CROSS | 46,126 | 42,322 | -2,570 | -13,312 | 53,874 | 352 |
| 2016 | OC-HL | 46,932 | 43,282 | 0,000 | -13,006 | 53,068 | 366 |
| 2016 | SWAP | 45,321 | 41,813 | -3,234 | -14,769 | 54,432 | 360 |
| 2016 | TIME-LAG1 | 46,932 | 43,282 | 0,000 | -13,006 | 53,068 | 366 |
| 2016 | TIME-LAG7 | 46,932 | 43,282 | 0,000 | -13,006 | 53,516 | 366 |
| 2016 | TIME-GAP7 | 48,919 | 45,075 | -2,005 | -10,407 | 53,645 | 366 |
| 2016 | TIME-REV | 46,932 | 43,282 | 0,000 | -13,006 | 54,982 | 366 |
| 2017 | LAST | 53,403 | — | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — | — |
| 2017 | TIME | 48,101 | 43,923 | -9,130 | -8,296 | 53,403 | 365 |
| 2017 | BODY | 53,160 | 50,208 | -2,628 | -1,695 | 54,657 | 341 |
| 2017 | EXTREMES | 49,743 | 46,197 | -6,914 | -5,408 | 53,403 | 365 |
| 2017 | CROSS | 53,757 | 50,749 | -0,307 | -0,626 | 53,403 | 358 |
| 2017 | OC-HL | 53,403 | 50,084 | 0,000 | -1,412 | 53,403 | 365 |
| 2017 | SWAP | 48,695 | 46,875 | -8,225 | -5,050 | 53,403 | 346 |
| 2017 | TIME-LAG1 | 50,663 | 47,260 | -6,755 | -3,858 | 54,588 | 365 |
| 2017 | TIME-LAG7 | 53,140 | 47,719 | -7,241 | -1,251 | 53,858 | 365 |
| 2017 | TIME-GAP7 | 52,575 | 48,752 | -4,883 | -1,598 | 55,522 | 365 |
| 2017 | TIME-REV | 48,101 | 43,923 | -9,130 | -8,296 | 53,403 | 365 |
| 2018 | LAST | 55,632 | — | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — | — |
| 2018 | TIME | 46,624 | 41,103 | -16,824 | -11,011 | 55,632 | 365 |
| 2018 | BODY | 51,173 | 47,511 | -10,144 | -5,022 | 56,042 | 350 |
| 2018 | EXTREMES | 53,866 | 49,890 | -3,746 | -1,994 | 55,632 | 365 |
| 2018 | CROSS | 55,331 | 52,343 | -1,137 | 0,639 | 55,632 | 352 |
| 2018 | OC-HL | 55,632 | 52,343 | 0,000 | 0,961 | 55,632 | 365 |
| 2018 | SWAP | 53,460 | 49,946 | -4,361 | -1,284 | 55,632 | 357 |
| 2018 | TIME-LAG1 | 55,632 | 52,343 | 0,000 | 0,961 | 55,632 | 365 |
| 2018 | TIME-LAG7 | 55,879 | 51,852 | -4,118 | -0,128 | 55,917 | 365 |
| 2018 | TIME-GAP7 | 47,910 | 44,652 | -12,192 | -6,900 | 57,587 | 365 |
| 2018 | TIME-REV | 46,624 | 41,103 | -16,824 | -11,011 | 55,632 | 365 |
| 2019 | LAST | 48,995 | — | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — | — |
| 2019 | TIME | 49,708 | 45,271 | -2,312 | -6,975 | 52,081 | 365 |
| 2019 | BODY | 47,548 | 44,352 | -7,347 | -6,514 | 51,916 | 344 |
| 2019 | EXTREMES | 52,479 | 49,557 | -1,299 | -1,629 | 52,553 | 365 |
| 2019 | CROSS | 49,609 | 44,938 | -0,876 | -7,100 | 49,892 | 351 |
| 2019 | OC-HL | 48,995 | 44,369 | 0,000 | -7,324 | 51,005 | 365 |
| 2019 | SWAP | 50,033 | 49,219 | -3,442 | -3,646 | 50,424 | 353 |
| 2019 | TIME-LAG1 | 50,077 | 45,632 | -1,611 | -5,752 | 52,630 | 365 |
| 2019 | TIME-LAG7 | 53,116 | 49,584 | -2,199 | -0,069 | 53,116 | 365 |
| 2019 | TIME-GAP7 | 56,242 | 52,650 | 1,725 | 2,482 | 56,655 | 365 |
| 2019 | TIME-REV | 49,708 | 45,271 | -2,312 | -6,975 | 52,081 | 365 |
| 2020–21 | LAST | 57,362 | — | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — | — |
| 2020–21 | TIME | 57,362 | 54,311 | 0,000 | 1,056 | 57,362 | 731 |
| 2020–21 | BODY | 48,589 | 45,904 | -12,758 | -7,856 | 57,362 | 722 |
| 2020–21 | EXTREMES | 54,705 | 51,811 | -4,995 | -0,912 | 57,362 | 731 |
| 2020–21 | CROSS | 56,731 | 53,778 | -1,521 | 0,532 | 57,362 | 695 |
| 2020–21 | OC-HL | 57,362 | 54,311 | 0,000 | 1,056 | 57,362 | 731 |
| 2020–21 | SWAP | 56,225 | 53,492 | -2,264 | 0,013 | 57,362 | 676 |
| 2020–21 | TIME-LAG1 | 52,203 | 50,583 | -8,306 | -3,652 | 57,362 | 731 |
| 2020–21 | TIME-LAG7 | 53,253 | 50,175 | -6,666 | -2,737 | 57,362 | 731 |
| 2020–21 | TIME-GAP7 | 49,664 | 46,968 | -11,717 | -6,627 | 57,362 | 731 |
| 2020–21 | TIME-REV | 57,362 | 54,311 | 0,000 | 1,056 | 57,362 | 731 |

## Résultats
- 2020–21, TIME=LAST exactement 57,362 %, OC-HL également (162 codes différents de TIME, aucune direction différente de LAST), TIME-REV alias exact des 6 fenêtres. CROSS 56,731 %, 5 réparations classe 0 / 11 dégâts classe 1, borne −1,521 LAST ; SWAP 56,225 %, 10 réparations classe 0 /21 dégâts classe 1, b−2,264. EXTREMES 54,705 %, 41 réparations classe 1 et 52 dégâts classe 0. BODY 48,589 %, 146R/209D. Le regroupement des quatre marques dans la même journée ne démontre aucun apport incrémental par rapport aux partitions.
- **TIME-GAP7 en 2019 : 56,242 %, borne absolue 52,650 %, bornes de différence +1,725 LAST et +2,482 COUNT8.** En 2020–21 : 49,664 %, b−11,717 LAST et −6,627 COUNT8, 164R/212D (classe0 59R127D/classe1 105R85D). Échec de transport, ne pas promouvoir ni retuner.
- 3/60 bornes positives LAST, 9 COUNT8 (dont alias LAST), 1 simultanément ; 18/60 égalité exacte LAST. Aucun score nominal ≥60 %. Maximum plafond dual 58,117 % sur TIME-GAP7 2015 (score 46,203 %). Tous les plafonds dual récents sont exactement LAST dans la tolérance de calcul. 

La séparation inter/intra est descriptive ; elle n'établit ni volatilité réalisée réelle ni causalité économique. CUT/TWIN gelés non reproduits par origine; comparaison locale uniquement. Aucun accès à la réserve ni conclusion de rentabilité.
