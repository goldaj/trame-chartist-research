# J+1 — retour d'une réponse : les horloges des extrêmes de clôture

**Non promu.** Le test isole le bénéfice du retour causal de la vraie réponse, sur les trois règles d'horloge de clôture antérieurement prometteuses ([parent](../20261231_d1_close_extrema_clock/REPORT.md)), plutôt que sur toute une séquence de prévisions. [Protocole](PROTOCOL.md) fixé avant calcul.

## Contrôle
Même calendrier BTC/USD Bitstamp 2012–2021, 3 653 jours ; six fenêtres DEV, aucune donnée de réserve 2022–26. 30/30 statiques identiques au parent. 116 tests de préfixe features ; 60 égalités de première décision, 60 inversions de première réponse et 60 contrôles de préfixe décision. Deux reprises 11,714 et 11,627 s identiques, FNV64 JSON compact `249cbf24d5ee7e91`. Gels étendus et online démarrent sur exactement les mêmes compteurs, même seuil et même repli ; seul le retour de réponse change. ROLL365 conserve uniquement les 365 observations précédentes.

| DEV | Politique | TRAIN figé BA% | Gel même état BA% | Online BA% | Borne feedback pp | R/D vs même gel | Borne vs LAST online pp | Borne vs COUNT online pp |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LAST-EXPAND | 44,059 | 44,059 | 43,310 | -2,238 | 14/17 | 0,000 | -20,642 |
| 2015 | COUNT8-EXPAND | 55,274 | 56,571 | 56,721 | -3,090 | 14/13 | 4,930 | 0,000 |
| 2015 | HIGH-EXPAND | 48,763 | 45,904 | 48,896 | 0,543 | 26/15 | 1,616 | -14,697 |
| 2015 | LOW-EXPAND | 52,903 | 50,658 | 49,811 | -1,636 | 1/4 | 1,919 | -12,411 |
| 2015 | ORDER-EXPAND | 47,382 | 44,322 | 47,533 | -0,578 | 63/49 | -2,259 | -15,667 |
| 2015 | LAST-ROLL365 | 44,059 | 55,941 | 55,941 | 0,000 | 0/0 | 0,000 | -3,039 |
| 2015 | COUNT8-ROLL365 | 55,274 | 57,934 | 54,993 | -5,621 | 18/28 | -4,824 | 0,000 |
| 2015 | HIGH-ROLL365 | 48,763 | 48,801 | 50,954 | -3,775 | 103/100 | -7,622 | -8,764 |
| 2015 | LOW-ROLL365 | 52,903 | 51,705 | 51,820 | -3,314 | 47/48 | -8,705 | -7,828 |
| 2015 | ORDER-ROLL365 | 47,382 | 51,686 | 53,480 | -2,799 | 71/65 | -6,215 | -5,706 |
| 2016 | LAST-EXPAND | 46,932 | 46,932 | 51,026 | -0,099 | 95/83 | 0,000 | -9,359 |
| 2016 | COUNT8-EXPAND | 54,954 | 55,256 | 55,256 | 0,000 | 0/0 | -1,693 | 0,000 |
| 2016 | HIGH-EXPAND | 49,176 | 48,782 | 48,288 | -1,401 | 6/6 | -8,331 | -12,479 |
| 2016 | LOW-EXPAND | 51,355 | 51,355 | 52,930 | -1,026 | 21/13 | -4,610 | -7,879 |
| 2016 | ORDER-EXPAND | 46,136 | 51,584 | 53,159 | -0,485 | 20/12 | -3,400 | -8,182 |
| 2016 | LAST-ROLL365 | 46,932 | 53,068 | 53,068 | 0,000 | 0/0 | 0,000 | -5,605 |
| 2016 | COUNT8-ROLL365 | 54,954 | 55,018 | 54,158 | -3,021 | 12/17 | -4,305 | 0,000 |
| 2016 | HIGH-ROLL365 | 49,176 | 53,562 | 49,707 | -8,435 | 22/33 | -7,930 | -9,536 |
| 2016 | LOW-ROLL365 | 51,355 | 53,901 | 54,441 | -1,449 | 16/12 | -1,959 | -3,606 |
| 2016 | ORDER-ROLL365 | 46,136 | 50,147 | 50,174 | -4,240 | 73/67 | -8,143 | -8,085 |
| 2017 | LAST-EXPAND | 53,403 | 46,597 | 48,317 | -0,885 | 25/18 | 0,000 | -6,241 |
| 2017 | COUNT8-EXPAND | 49,180 | 49,180 | 49,379 | -0,684 | 4/5 | -5,084 | 0,000 |
| 2017 | HIGH-EXPAND | 47,844 | 47,844 | 47,201 | -3,493 | 28/21 | -5,821 | -7,936 |
| 2017 | LOW-EXPAND | 52,405 | 52,436 | 52,513 | -1,598 | 9/11 | -1,706 | -4,667 |
| 2017 | ORDER-EXPAND | 50,039 | 48,613 | 50,086 | -0,246 | 18/20 | -2,997 | -5,767 |
| 2017 | LAST-ROLL365 | 53,403 | 46,597 | 50,713 | 0,434 | 67/51 | 0,000 | -6,061 |
| 2017 | COUNT8-ROLL365 | 49,180 | 47,445 | 52,681 | -0,244 | 86/74 | -2,706 | 0,000 |
| 2017 | HIGH-ROLL365 | 47,844 | 48,133 | 48,885 | -2,412 | 45/45 | -6,671 | -10,048 |
| 2017 | LOW-ROLL365 | 52,405 | 47,901 | 48,625 | -3,395 | 57/45 | -6,394 | -8,863 |
| 2017 | ORDER-ROLL365 | 50,039 | 49,454 | 47,335 | -5,875 | 52/57 | -7,358 | -10,181 |
| 2018 | LAST-EXPAND | 55,632 | 44,368 | 50,140 | -1,078 | 122/101 | 0,000 | -8,354 |
| 2018 | COUNT8-EXPAND | 51,347 | 50,620 | 53,218 | 0,332 | 17/8 | -1,738 | 0,000 |
| 2018 | HIGH-EXPAND | 46,550 | 50,439 | 49,848 | -1,650 | 8/10 | -4,977 | -7,561 |
| 2018 | LOW-EXPAND | 50,919 | 50,524 | 49,986 | -1,099 | 0/2 | -6,517 | -7,131 |
| 2018 | ORDER-EXPAND | 50,186 | 50,635 | 49,043 | -2,732 | 2/8 | -7,873 | -8,319 |
| 2018 | LAST-ROLL365 | 55,632 | 44,368 | 50,129 | 0,539 | 106/85 | 0,000 | -7,186 |
| 2018 | COUNT8-ROLL365 | 51,347 | 51,400 | 51,352 | -3,368 | 33/34 | -4,732 | 0,000 |
| 2018 | HIGH-ROLL365 | 46,550 | 47,477 | 50,814 | -1,150 | 84/71 | -2,520 | -5,729 |
| 2018 | LOW-ROLL365 | 50,919 | 50,824 | 51,858 | -1,882 | 45/41 | -2,193 | -5,760 |
| 2018 | ORDER-ROLL365 | 50,186 | 50,098 | 50,430 | -3,816 | 48/47 | -5,016 | -7,249 |
| 2019 | LAST-EXPAND | 48,995 | 51,005 | 51,005 | 0,000 | 0/0 | 0,000 | -3,011 |
| 2019 | COUNT8-EXPAND | 50,239 | 50,506 | 50,506 | 0,000 | 0/0 | -4,483 | 0,000 |
| 2019 | HIGH-EXPAND | 54,434 | 53,415 | 52,867 | -2,576 | 22/24 | -2,140 | -2,610 |
| 2019 | LOW-EXPAND | 58,153 | 53,635 | 57,256 | 0,595 | 26/14 | -0,643 | 0,616 |
| 2019 | ORDER-EXPAND | 54,261 | 52,418 | 56,572 | 1,878 | 28/13 | 0,050 | 1,375 |
| 2019 | LAST-ROLL365 | 48,995 | 51,005 | 51,005 | 0,000 | 0/0 | 0,000 | -4,234 |
| 2019 | COUNT8-ROLL365 | 50,239 | 46,319 | 51,055 | -0,754 | 73/56 | -4,734 | 0,000 |
| 2019 | HIGH-ROLL365 | 54,434 | 53,946 | 53,947 | -2,605 | 20/19 | -0,888 | -1,594 |
| 2019 | LOW-ROLL365 | 58,153 | 49,510 | 52,700 | -0,564 | 51/40 | -1,859 | -2,515 |
| 2019 | ORDER-ROLL365 | 54,261 | 55,692 | 54,512 | -4,654 | 35/39 | -1,310 | -1,913 |
| 2020–21 | LAST-EXPAND | 57,362 | 57,362 | 57,362 | 0,000 | 0/0 | 0,000 | 1,015 |
| 2020–21 | COUNT8-EXPAND | 52,992 | 53,069 | 53,069 | 0,000 | 0/0 | -7,757 | 0,000 |
| 2020–21 | HIGH-EXPAND | 58,244 | 48,625 | 56,393 | 4,681 | 139/100 | -3,099 | -0,615 |
| 2020–21 | LOW-EXPAND | 51,916 | 50,470 | 51,120 | -0,428 | 17/13 | -11,195 | -6,355 |
| 2020–21 | ORDER-EXPAND | 49,738 | 50,292 | 50,139 | -1,404 | 12/14 | -10,331 | -6,443 |
| 2020–21 | LAST-ROLL365 | 57,362 | 57,362 | 56,535 | -1,933 | 1/7 | 0,000 | 1,558 |
| 2020–21 | COUNT8-ROLL365 | 52,992 | 49,710 | 52,548 | -1,153 | 166/152 | -6,688 | 0,000 |
| 2020–21 | HIGH-ROLL365 | 58,244 | 47,742 | 56,274 | 5,056 | 173/125 | -2,713 | 1,221 |
| 2020–21 | LOW-ROLL365 | 51,916 | 52,486 | 54,693 | -2,180 | 156/148 | -4,780 | -0,867 |
| 2020–21 | ORDER-ROLL365 | 49,738 | 45,801 | 55,361 | 5,645 | 248/176 | -4,099 | -0,758 |

## Résultats
- **9/60** comparaisons ont une borne positive contre le gel à même état initial, 36 gains ponctuels, 8 alias. Ce sont des effets localisés. 2020–21 HIGH-EXPAND : 58,244 % TRAIN → 48,625 % état étendu figé → 56,393 % online. Le feedback rend +7,769 points contre le gel étendu, borne +4,681, 139R/100D ; mais **toujours inférieur à TRAIN et LAST57,362**, borne −3,099 vs LAST online. Le 365 donne 47,742→56,274 %, borne +5,056 feedback, −2,713 LAST online.
- 2019 LOW-EXPAND 58,153 TRAIN → 53,635 gel étendu →57,256 online, borne +0,595 feedback mais −0,643 vs LAST online. ORDER-EXPAND 54,261→52,418→56,572,28R/13D, borne +1,878 feedback et +0,050/+1,375 vs LAST/COUNT online. **Unique conjonction 1/60**, abs BA <60, puis 50,139 % en 2020–21 et aucune borne positive vs témoins.
- ORDER-ROLL365 récent 45,801 →55,361, 248R176D, borne +5,645 contre gel faible, mais −4,099 vs LAST et −0,758 vs COUNT online. Aucun nouveau modèle à ≥60. Meilleur online parmi les cinq est LAST-EXPAND57,362 ; meilleur des trois non-témoins LOW-EXPAND57,256 en 2019. La remontée d'un gel dégradé ne suffit donc pas à établir un progrès sur la meilleure stratégie.
- Échantillons réutilisés, pas d'inférence hors période ; bornes descriptives appariées, 1 000 blocs 30 jours. Il faut conserver cette adaptation comme témoin causal, sans retuner les fenêtres sur ces scores.

**150 évaluations/rejeux (30 reprises parent, 60 gels nouveaux et 60 politiques en ligne), zéro nouvel alphabet.** Données brutes et décisions par origine absentes du dépôt.
