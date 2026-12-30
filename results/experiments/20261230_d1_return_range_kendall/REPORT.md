# Concordance ordinale rendement/étendue — J+1

[Protocole préalable](PROTOCOL.md), commit 034d00e2765bbc56faca1d70675e3b9994632c0f. **Négatif : aucune borne positive simultanément contre LAST et COUNT8 et aucun score nominal ≥60 %.** Une possibilité rétrospective >60 % est limitée à un témoin 2017, non détectée causalement.

Contrôles : 6 561 fixtures, 6 454 distinctions de bin contre rotation dans le test synthétique de concordance parfaite, 116 préfixes; 12/12 BA témoins parent exactement reproduites. Deux replays identiques 6.564 et 6.689s, FNV64 JSON compact b02f048c5bb14bce. Le numérateur de Kendall est une statistique de co-ordre, non une causalité et les paires ne sont pas indépendantes. Les produits croisés exacts sont contrôlés, données bornées 2012–21, aucune réserve.

| Période | Bras | BA % | Borne absolue % | b vs LAST pt | b vs COUNT8 pt | Plafond dual % | Appui dual |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — | — |
| 2015 | TAU-SIGNED | 50,741 | 47,046 | 2,015 | -9,522 | 57,372 | 340 |
| 2015 | TAU-ABS | 47,083 | 42,734 | -0,029 | -14,299 | 56,457 | 359 |
| 2015 | TAU-SIGN | 52,368 | 48,683 | 3,574 | -8,394 | 57,920 | 325 |
| 2015 | TAU-BODY | 54,742 | 51,903 | 6,566 | -4,689 | 58,369 | 362 |
| 2015 | TAU-ROT | 51,104 | 47,897 | 2,803 | -8,821 | 56,970 | 365 |
| 2015 | TAU-LAG7 | 46,801 | 43,002 | -1,955 | -13,531 | 58,569 | 365 |
| 2015 | TAU-REV | 50,676 | 46,098 | 0,616 | -10,948 | 57,584 | 365 |
| 2015 | TAU-LEVEL | 52,849 | 49,340 | 4,751 | -7,548 | 56,004 | 336 |
| 2015 | TAU-CHANGE | 50,957 | 47,705 | 0,490 | -9,766 | 55,826 | 343 |
| 2015 | TAU-LOC | 50,433 | 49,130 | 2,236 | -8,122 | 56,374 | 364 |
| 2016 | LAST | 46,932 | — | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — | — |
| 2016 | TAU-SIGNED | 48,013 | 44,440 | -2,155 | -11,713 | 56,584 | 346 |
| 2016 | TAU-ABS | 48,947 | 45,299 | -0,918 | -11,082 | 53,114 | 362 |
| 2016 | TAU-SIGN | 48,443 | 44,551 | -3,266 | -12,247 | 55,027 | 320 |
| 2016 | TAU-BODY | 53,718 | 49,831 | 2,065 | -4,645 | 55,055 | 356 |
| 2016 | TAU-ROT | 49,029 | 45,778 | -1,698 | -9,940 | 57,656 | 366 |
| 2016 | TAU-LAG7 | 50,256 | 47,143 | -0,297 | -9,417 | 55,696 | 346 |
| 2016 | TAU-REV | 46,777 | 43,249 | -5,791 | -13,871 | 56,658 | 366 |
| 2016 | TAU-LEVEL | 51,557 | 48,162 | 0,695 | -7,819 | 58,104 | 347 |
| 2016 | TAU-CHANGE | 48,150 | 43,120 | -5,332 | -13,137 | 54,203 | 366 |
| 2016 | TAU-LOC | 46,932 | 43,282 | 0,000 | -13,006 | 52,198 | 352 |
| 2017 | LAST | 53,403 | — | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — | — |
| 2017 | TAU-SIGNED | 48,026 | 43,091 | -10,400 | -7,313 | 55,214 | 355 |
| 2017 | TAU-ABS | 49,292 | 47,145 | -7,842 | -4,344 | 53,403 | 327 |
| 2017 | TAU-SIGN | 49,180 | 44,901 | -9,223 | -6,204 | 54,327 | 288 |
| 2017 | TAU-BODY | 49,963 | 45,616 | -7,975 | -5,399 | 54,789 | 350 |
| 2017 | TAU-ROT | 48,057 | 42,343 | -10,479 | -6,429 | 57,412 | 354 |
| 2017 | TAU-LAG7 | 53,954 | 49,932 | -4,502 | -0,658 | 55,969 | 365 |
| 2017 | TAU-REV | 46,016 | 42,052 | -12,651 | -9,000 | 56,042 | 334 |
| 2017 | TAU-LEVEL | 49,256 | 44,635 | -8,748 | -5,770 | 56,290 | 348 |
| 2017 | TAU-CHANGE | 50,687 | 46,667 | -7,530 | -5,017 | 61,251 | 340 |
| 2017 | TAU-LOC | 49,525 | 47,742 | -7,333 | -3,254 | 55,491 | 347 |
| 2018 | LAST | 55,632 | — | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — | — |
| 2018 | TAU-SIGNED | 49,703 | 46,470 | -10,721 | -5,339 | 57,266 | 338 |
| 2018 | TAU-ABS | 52,488 | 49,384 | -7,234 | -2,859 | 55,632 | 351 |
| 2018 | TAU-SIGN | 50,472 | 46,519 | -9,747 | -4,835 | 57,929 | 365 |
| 2018 | TAU-BODY | 52,675 | 48,851 | -8,041 | -2,345 | 55,764 | 308 |
| 2018 | TAU-ROT | 55,837 | 50,867 | -4,224 | -1,511 | 58,034 | 355 |
| 2018 | TAU-LAG7 | 48,970 | 44,490 | -12,639 | -7,552 | 55,716 | 327 |
| 2018 | TAU-REV | 55,600 | 51,826 | -5,761 | -0,251 | 58,293 | 365 |
| 2018 | TAU-LEVEL | 54,273 | 50,831 | -5,786 | -0,670 | 57,492 | 365 |
| 2018 | TAU-CHANGE | 50,339 | 47,012 | -8,234 | -4,523 | 55,985 | 327 |
| 2018 | TAU-LOC | 55,157 | 51,291 | -2,056 | -0,422 | 55,632 | 349 |
| 2019 | LAST | 48,995 | — | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — | — |
| 2019 | TAU-SIGNED | 54,460 | 51,693 | -0,600 | 0,466 | 54,679 | 365 |
| 2019 | TAU-ABS | 48,496 | 42,940 | -2,870 | -8,619 | 50,774 | 360 |
| 2019 | TAU-SIGN | 52,019 | 47,698 | -3,011 | -4,569 | 52,900 | 347 |
| 2019 | TAU-BODY | 53,563 | 50,251 | -0,709 | -0,473 | 57,752 | 353 |
| 2019 | TAU-ROT | 50,329 | 46,712 | -5,647 | -3,836 | 55,292 | 347 |
| 2019 | TAU-LAG7 | 53,647 | 48,404 | -0,901 | -3,127 | 57,474 | 365 |
| 2019 | TAU-REV | 52,003 | 46,380 | -1,655 | -5,784 | 55,241 | 365 |
| 2019 | TAU-LEVEL | 51,438 | 47,232 | -2,101 | -4,340 | 54,511 | 365 |
| 2019 | TAU-CHANGE | 52,051 | 47,008 | -1,350 | -5,001 | 55,596 | 341 |
| 2019 | TAU-LOC | 49,651 | 48,659 | -4,008 | -4,133 | 51,354 | 365 |
| 2020–21 | LAST | 57,362 | — | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — | — |
| 2020–21 | TAU-SIGNED | 49,912 | 47,223 | -12,161 | -6,331 | 58,122 | 731 |
| 2020–21 | TAU-ABS | 51,315 | 49,994 | -9,208 | -4,520 | 57,362 | 726 |
| 2020–21 | TAU-SIGN | 53,949 | 51,345 | -6,143 | -2,807 | 57,531 | 650 |
| 2020–21 | TAU-BODY | 51,821 | 49,053 | -9,211 | -4,061 | 57,362 | 679 |
| 2020–21 | TAU-ROT | 52,977 | 50,097 | -8,341 | -3,613 | 58,750 | 731 |
| 2020–21 | TAU-LAG7 | 51,335 | 48,237 | -10,726 | -6,135 | 58,012 | 731 |
| 2020–21 | TAU-REV | 51,211 | 48,362 | -9,859 | -5,639 | 57,362 | 731 |
| 2020–21 | TAU-LEVEL | 50,718 | 47,948 | -11,506 | -5,723 | 57,362 | 701 |
| 2020–21 | TAU-CHANGE | 51,144 | 48,717 | -9,782 | -4,610 | 57,362 | 633 |
| 2020–21 | TAU-LOC | 57,362 | 54,311 | 0,000 | 1,056 | 57,395 | 713 |

- TAU-SIGNED en 2020–21 : 49,912 % vs LAST57,362, 181R228D (classe0 63R126D, classe1 118R102D), b−12,161 LAST, −6,331 COUNT8, −7,194 rotation. 731/731 appui dual ; la faible BA ne provient pas d'une absence d'appui. TAU-ABS51,315 %, 169R182D (classe0 2R182D; classe1 167R0D), b−9,208 LAST. Le score de classe1 seul serait trompeur. TAU-LEVEL change 93 codes vs SIGNED mais ne l'améliore pas robustement. 
- TAU-LOC exactement LAST récent, malgré 583 codes distincts de SIGNED. 10/60 bornes positives LAST (8 en 2015, 2 en 2016, dont témoins), 2 COUNT8, 0 deux ; 2 alias LAST, aucun score ≥60. 
- Seul plafond dual ≥60 : **TAU-CHANGE 2017, 61,251 %, score réel 50,687 %, appui 340/365, b−7,530 LAST et −5,017 COUNT**. Les réponses connues déterminent ce plafond, pas une grammaire qui sait décider. En 2020–21 cap57,362, réel51,144 %. Ne pas sélectionner après résultats ni retuner.

Rejeu `node run.js <CSV borné>` ; [résultats agrégés](results.json), CUT/TWIN gelés non reproduits par origine. Aucune conclusion de rentabilité, aucun ordre, réserve fermée.
