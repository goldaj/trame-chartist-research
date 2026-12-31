# GRAM — retour causal de la vraie réponse, barrières et nul apparié

**Non promu.** L'apprentissage par un token à la fois peut relever une règle de son gel faible, mais cette hausse est-elle spécifique à son ordre grammatical ? Comparer les trois règles et leurs rotations conditionnelles appariées, mêmes règles de retour causal. [Protocole](PROTOCOL.md) fixé avant calcul.

## Contrôle
48/48 BA TRAIN exactes contre le [parent](../20261231_gram_barrier_conditional_null/REPORT.md). 6 561 mots synthétiques, neutralités et deux histogrammes conservés dans le nul, dernières quatre positions intactes ; 116 préfixes des features, 96 égalités initiales, 96 perturbations de première réponse et 96 contrôles préfixes. Même CSV Bitstamp 2012–21, FNV d'entrée contrôlé, réserve fermée. Deux reprises 14,425 s / 14,189 s identiques, FNV64 JSON compact `9e07f4c79362d6df`. Gels étendus et online démarrent sur exactement les mêmes compteurs, EXPAND ou ROLL365, aucun nouveau seuil. Les nuls sont des contrôles déterministes de structure intra-mot, non tests indépendants ou valeurs p.

| DEV | Politique | TRAIN BA% | Gel même état BA% | Online BA% | Borne feedback pp | R/D vs gel | Borne vs LAST online pp | Borne vs COUNT online pp | Borne vs apparié online pp |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LAST-EXPAND | 44,059 | 44,059 | 43,310 | -2,238 | 14/17 | 0,000 | -20,642 | — |
| 2015 | COUNT8-EXPAND | 55,274 | 56,571 | 56,721 | -3,090 | 14/13 | 4,930 | 0,000 | — |
| 2015 | EXCESS-EXPAND | 48,397 | 47,180 | 48,195 | -1,135 | 24/19 | 0,553 | -15,694 | -4,123 |
| 2015 | EXCESS-FIXED-EXPAND | 46,818 | 47,396 | 48,960 | -0,592 | 25/18 | 1,905 | -14,739 | -3,214 |
| 2015 | LAST-EXPAND | 45,540 | 47,001 | 45,686 | -3,026 | 18/24 | -0,284 | -17,636 | -4,024 |
| 2015 | LAST-FIXED-EXPAND | 44,939 | 44,640 | 46,335 | -1,733 | 46/40 | -0,018 | -16,769 | -2,278 |
| 2015 | SURVIVORS-EXPAND | 51,303 | 47,551 | 48,962 | -1,192 | 21/17 | -0,054 | -14,124 | -4,502 |
| 2015 | SURVIVORS-FIXED-EXPAND | 51,618 | 46,803 | 50,206 | -0,202 | 45/35 | 0,180 | -11,164 | -2,187 |
| 2015 | LAST-ROLL365 | 44,059 | 55,941 | 55,941 | 0,000 | 0/0 | 0,000 | -3,039 | — |
| 2015 | COUNT8-ROLL365 | 55,274 | 57,934 | 54,993 | -5,621 | 18/28 | -4,824 | 0,000 | — |
| 2015 | EXCESS-ROLL365 | 48,397 | 48,213 | 51,441 | -0,340 | 74/60 | -8,301 | -8,739 | -3,198 |
| 2015 | EXCESS-FIXED-ROLL365 | 46,818 | 52,918 | 52,204 | -4,406 | 50/52 | -7,658 | -7,742 | -1,111 |
| 2015 | LAST-ROLL365 | 45,540 | 52,601 | 55,657 | -0,203 | 38/28 | -2,510 | -3,281 | -1,020 |
| 2015 | LAST-FIXED-ROLL365 | 44,939 | 52,933 | 55,457 | -1,233 | 39/31 | -2,403 | -3,286 | -1,577 |
| 2015 | SURVIVORS-ROLL365 | 51,303 | 47,085 | 50,673 | -1,388 | 78/66 | -8,851 | -8,954 | -2,420 |
| 2015 | SURVIVORS-FIXED-ROLL365 | 51,618 | 48,083 | 50,607 | -3,313 | 83/75 | -8,841 | -8,858 | -2,632 |
| 2016 | LAST-EXPAND | 46,932 | 46,932 | 51,026 | -0,099 | 95/83 | 0,000 | -9,359 | — |
| 2016 | COUNT8-EXPAND | 54,954 | 55,256 | 55,256 | 0,000 | 0/0 | -1,693 | 0,000 | — |
| 2016 | EXCESS-EXPAND | 48,608 | 48,297 | 49,799 | -2,740 | 64/48 | -5,762 | -11,232 | -5,822 |
| 2016 | EXCESS-FIXED-EXPAND | 49,652 | 52,958 | 52,875 | -0,647 | 1/1 | -2,930 | -7,870 | -0,053 |
| 2016 | LAST-EXPAND | 48,516 | 52,427 | 50,659 | -3,770 | 2/7 | -4,939 | -8,682 | -2,132 |
| 2016 | LAST-FIXED-EXPAND | 47,885 | 51,832 | 49,075 | -4,585 | 9/23 | -6,400 | -11,721 | -4,973 |
| 2016 | SURVIVORS-EXPAND | 47,930 | 50,842 | 50,522 | -0,987 | 0/1 | -6,784 | -8,791 | -1,683 |
| 2016 | SURVIVORS-FIXED-EXPAND | 49,139 | 51,163 | 50,925 | -0,708 | 0/1 | -6,062 | -8,281 | -0,893 |
| 2016 | LAST-ROLL365 | 46,932 | 53,068 | 53,068 | 0,000 | 0/0 | 0,000 | -5,605 | — |
| 2016 | COUNT8-ROLL365 | 54,954 | 55,018 | 54,158 | -3,021 | 12/17 | -4,305 | 0,000 | — |
| 2016 | EXCESS-ROLL365 | 48,608 | 53,068 | 46,786 | -10,796 | 18/43 | -10,796 | -12,165 | -6,702 |
| 2016 | EXCESS-FIXED-ROLL365 | 49,652 | 53,223 | 50,577 | -3,847 | 1/9 | -6,411 | -7,344 | 0,725 |
| 2016 | LAST-ROLL365 | 48,516 | 53,068 | 52,353 | -3,481 | 33/36 | -3,481 | -6,803 | -1,245 |
| 2016 | LAST-FIXED-ROLL365 | 47,885 | 53,068 | 52,179 | -3,619 | 27/29 | -3,619 | -6,621 | -1,666 |
| 2016 | SURVIVORS-ROLL365 | 47,930 | 53,068 | 51,200 | -5,134 | 32/35 | -5,134 | -6,899 | -0,688 |
| 2016 | SURVIVORS-FIXED-ROLL365 | 49,139 | 53,068 | 49,927 | -6,319 | 28/36 | -6,319 | -8,345 | -3,021 |
| 2017 | LAST-EXPAND | 53,403 | 46,597 | 48,317 | -0,885 | 25/18 | 0,000 | -6,241 | — |
| 2017 | COUNT8-EXPAND | 49,180 | 49,180 | 49,379 | -0,684 | 4/5 | -5,084 | 0,000 | — |
| 2017 | EXCESS-EXPAND | 46,260 | 46,172 | 50,117 | 0,582 | 30/25 | -2,684 | -5,306 | -6,838 |
| 2017 | EXCESS-FIXED-EXPAND | 52,728 | 52,958 | 53,680 | -1,105 | 9/4 | 0,619 | -1,814 | 0,623 |
| 2017 | LAST-EXPAND | 51,417 | 51,417 | 52,047 | -1,197 | 13/7 | -1,512 | -2,880 | -1,740 |
| 2017 | LAST-FIXED-EXPAND | 49,486 | 49,486 | 51,098 | -1,241 | 15/15 | -2,191 | -5,090 | -3,547 |
| 2017 | SURVIVORS-EXPAND | 47,195 | 47,195 | 46,765 | -1,473 | 4/4 | -7,277 | -8,905 | -4,300 |
| 2017 | SURVIVORS-FIXED-EXPAND | 49,007 | 49,007 | 48,807 | -1,341 | 5/4 | -5,063 | -6,770 | 0,084 |
| 2017 | LAST-ROLL365 | 53,403 | 46,597 | 50,713 | 0,434 | 67/51 | 0,000 | -6,061 | — |
| 2017 | COUNT8-ROLL365 | 49,180 | 47,445 | 52,681 | -0,244 | 86/74 | -2,706 | 0,000 | — |
| 2017 | EXCESS-ROLL365 | 46,260 | 50,634 | 48,132 | -4,790 | 23/25 | -6,305 | -10,288 | -6,117 |
| 2017 | EXCESS-FIXED-ROLL365 | 52,728 | 48,837 | 48,840 | -4,851 | 76/62 | -5,301 | -9,687 | -4,564 |
| 2017 | LAST-ROLL365 | 51,417 | 50,866 | 47,551 | -7,074 | 58/57 | -6,761 | -9,749 | -3,850 |
| 2017 | LAST-FIXED-ROLL365 | 49,486 | 48,074 | 48,642 | -3,017 | 61/59 | -6,040 | -9,617 | -1,558 |
| 2017 | SURVIVORS-ROLL365 | 47,195 | 44,925 | 54,829 | 3,389 | 124/95 | -0,926 | -3,218 | 0,868 |
| 2017 | SURVIVORS-FIXED-ROLL365 | 49,007 | 45,600 | 50,237 | -1,197 | 101/93 | -5,117 | -7,067 | -9,080 |
| 2018 | LAST-EXPAND | 55,632 | 44,368 | 50,140 | -1,078 | 122/101 | 0,000 | -8,354 | — |
| 2018 | COUNT8-EXPAND | 51,347 | 50,620 | 53,218 | 0,332 | 17/8 | -1,738 | 0,000 | — |
| 2018 | EXCESS-EXPAND | 55,330 | 52,500 | 52,738 | -1,407 | 7/6 | -4,557 | -5,023 | -1,913 |
| 2018 | EXCESS-FIXED-EXPAND | 52,685 | 52,211 | 52,211 | 0,000 | 0/0 | -5,445 | -6,378 | -2,792 |
| 2018 | LAST-EXPAND | 45,187 | 45,197 | 45,487 | -0,278 | 2/1 | -10,203 | -11,942 | -5,828 |
| 2018 | LAST-FIXED-EXPAND | 50,667 | 45,166 | 47,995 | -0,075 | 39/30 | -7,111 | -8,781 | -0,623 |
| 2018 | SURVIVORS-EXPAND | 49,245 | 50,841 | 50,572 | -0,794 | 0/1 | -4,835 | -7,515 | -1,720 |
| 2018 | SURVIVORS-FIXED-EXPAND | 49,814 | 50,852 | 50,852 | 0,000 | 0/0 | -5,456 | -7,560 | -1,363 |
| 2018 | LAST-ROLL365 | 55,632 | 44,368 | 50,129 | 0,539 | 106/85 | 0,000 | -7,186 | — |
| 2018 | COUNT8-ROLL365 | 51,347 | 51,400 | 51,352 | -3,368 | 33/34 | -4,732 | 0,000 | — |
| 2018 | EXCESS-ROLL365 | 55,330 | 44,368 | 51,261 | 2,211 | 86/62 | -4,331 | -6,880 | -2,129 |
| 2018 | EXCESS-FIXED-ROLL365 | 52,685 | 49,276 | 50,803 | -1,988 | 47/43 | -4,696 | -7,110 | -3,068 |
| 2018 | LAST-ROLL365 | 45,187 | 44,368 | 52,021 | 1,939 | 124/96 | -0,847 | -5,764 | -0,534 |
| 2018 | LAST-FIXED-ROLL365 | 50,667 | 44,368 | 50,240 | 0,367 | 114/92 | -2,711 | -7,444 | -4,024 |
| 2018 | SURVIVORS-ROLL365 | 49,245 | 43,900 | 46,851 | -2,518 | 81/71 | -8,127 | -12,080 | -4,308 |
| 2018 | SURVIVORS-FIXED-ROLL365 | 49,814 | 43,900 | 47,699 | -2,274 | 113/100 | -6,579 | -10,879 | -2,725 |
| 2019 | LAST-EXPAND | 48,995 | 51,005 | 51,005 | 0,000 | 0/0 | 0,000 | -3,011 | — |
| 2019 | COUNT8-EXPAND | 50,239 | 50,506 | 50,506 | 0,000 | 0/0 | -4,483 | 0,000 | — |
| 2019 | EXCESS-EXPAND | 44,510 | 46,404 | 46,122 | -0,820 | 0/1 | -10,800 | -9,815 | -1,198 |
| 2019 | EXCESS-FIXED-EXPAND | 43,479 | 43,479 | 44,476 | -0,208 | 8/4 | -12,408 | -11,301 | -4,620 |
| 2019 | LAST-EXPAND | 47,926 | 52,618 | 52,352 | -0,739 | 0/1 | -3,753 | -2,343 | -0,831 |
| 2019 | LAST-FIXED-EXPAND | 48,275 | 52,950 | 52,418 | -1,117 | 0/2 | -4,005 | -2,256 | -0,781 |
| 2019 | SURVIVORS-EXPAND | 46,966 | 46,966 | 47,880 | -0,275 | 8/5 | -6,769 | -7,067 | -0,516 |
| 2019 | SURVIVORS-FIXED-EXPAND | 46,434 | 46,434 | 45,288 | -2,925 | 11/15 | -8,921 | -8,886 | -5,109 |
| 2019 | LAST-ROLL365 | 48,995 | 51,005 | 51,005 | 0,000 | 0/0 | 0,000 | -4,234 | — |
| 2019 | COUNT8-ROLL365 | 50,239 | 46,319 | 51,055 | -0,754 | 73/56 | -4,734 | 0,000 | — |
| 2019 | EXCESS-ROLL365 | 44,510 | 48,684 | 53,796 | 0,105 | 110/96 | -0,053 | -1,426 | -2,985 |
| 2019 | EXCESS-FIXED-ROLL365 | 43,479 | 51,005 | 54,643 | 0,844 | 58/46 | 0,844 | 0,080 | -1,562 |
| 2019 | LAST-ROLL365 | 47,926 | 51,005 | 51,952 | -1,862 | 22/19 | -1,862 | -3,487 | -3,062 |
| 2019 | LAST-FIXED-ROLL365 | 48,275 | 51,005 | 53,098 | -0,408 | 20/13 | -0,408 | -2,670 | -0,575 |
| 2019 | SURVIVORS-ROLL365 | 46,966 | 51,772 | 52,484 | -2,981 | 54/53 | -3,072 | -4,141 | -3,719 |
| 2019 | SURVIVORS-FIXED-ROLL365 | 46,434 | 50,974 | 52,832 | -2,517 | 71/66 | -1,674 | -3,566 | -3,077 |
| 2020–21 | LAST-EXPAND | 57,362 | 57,362 | 57,362 | 0,000 | 0/0 | 0,000 | 1,015 | — |
| 2020–21 | COUNT8-EXPAND | 52,992 | 53,069 | 53,069 | 0,000 | 0/0 | -7,757 | 0,000 | — |
| 2020–21 | EXCESS-EXPAND | 49,603 | 49,603 | 53,623 | 1,373 | 109/77 | -6,194 | -2,086 | -0,912 |
| 2020–21 | EXCESS-FIXED-EXPAND | 47,142 | 48,251 | 52,964 | 2,087 | 105/71 | -7,468 | -3,251 | -2,692 |
| 2020–21 | LAST-EXPAND | 55,345 | 55,091 | 53,786 | -2,398 | 3/13 | -6,960 | -2,574 | -2,253 |
| 2020–21 | LAST-FIXED-EXPAND | 54,889 | 54,635 | 53,887 | -2,971 | 44/56 | -6,410 | -1,928 | -2,189 |
| 2020–21 | SURVIVORS-EXPAND | 53,973 | 55,235 | 54,668 | -1,634 | 17/18 | -5,402 | -1,820 | -0,949 |
| 2020–21 | SURVIVORS-FIXED-EXPAND | 54,099 | 55,361 | 54,745 | -1,837 | 19/20 | -5,257 | -1,712 | -0,863 |
| 2020–21 | LAST-ROLL365 | 57,362 | 57,362 | 56,535 | -1,933 | 1/7 | 0,000 | 1,558 | — |
| 2020–21 | COUNT8-ROLL365 | 52,992 | 49,710 | 52,548 | -1,153 | 166/152 | -6,688 | 0,000 | — |
| 2020–21 | EXCESS-ROLL365 | 49,603 | 51,381 | 54,028 | -1,202 | 138/114 | -4,419 | -0,847 | -1,772 |
| 2020–21 | EXCESS-FIXED-ROLL365 | 47,142 | 52,983 | 53,930 | -2,475 | 110/97 | -5,052 | -1,650 | -1,858 |
| 2020–21 | LAST-ROLL365 | 55,345 | 50,090 | 54,717 | 1,771 | 156/126 | -4,293 | -0,712 | -0,595 |
| 2020–21 | LAST-FIXED-ROLL365 | 54,889 | 49,094 | 54,592 | 2,476 | 167/133 | -4,309 | -1,031 | -0,829 |
| 2020–21 | SURVIVORS-ROLL365 | 53,973 | 47,954 | 55,131 | 2,684 | 219/173 | -2,998 | 0,019 | -0,787 |
| 2020–21 | SURVIVORS-FIXED-ROLL365 | 54,099 | 49,407 | 54,181 | 0,908 | 177/139 | -3,863 | -1,174 | -2,445 |

## Conclusion

- 16/96 bornes positives de feedback à état identique ; 8 sur les 36 règles réelles, les autres témoins compris. 55 gains ponctuels,10 mêmes décisions. **0/36 règles réelles conjointement positives vs LAST/COUNT online** ; 1/36 positive contre apparié (SURVIVORS-ROLL365 en 2017 uniquement). Meilleure réelle 55,657 % LAST-ROLL365 en 2015, sous son témoin LAST-ROLL365 55,941 %, borne −2,510.
- SURVIVORS-ROLL365 **2017 47,195→44,925 gel→54,829 online**, 124R95D, borne +3,389 contre gel, +0,868 contre nul (50,237), mais −0,926 et −3,218 vs LAST/COUNT online. Récent 53,973→47,954→55,131,219R173D, borne +2,684 contre gel, mais −2,998 LAST et −0,787 nul. Pas de transport conjoint. 
- EXCESS-EXPAND récent 49,603→49,603→53,623,109R77D,b+1,373 contre gel ; le nul EXCESS-FIXED 47,142→48,251→52,964 gagne lui aussi,b+2,087 contre son gel. La règle réelle ne dépasse pas le nul avec borne positive (−0,912), ni LAST57,362 (−6,194). Une partie de l'amélioration de retour existe donc même sous le contrôle d'ordre. Ni effet de structure propre validé ni score ≥60.
- Toutes ces fenêtres ont déjà servi à l'exploration. Ne pas sélectionner après les résultats la durée de retour, l'alphabet ou le nul. Borne descriptive par 1 000 blocs de30 jours ; aucun score additionnel en réserve ou données par bougie publiées.

**240 évaluations/rejeux (48 parent,96 gels,96 politiques online), zéro nouvel alphabet.**
