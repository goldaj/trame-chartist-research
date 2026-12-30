# Forme cyclique d'un pont centré de désaccords — J+1

[Protocole](PROTOCOL.md) gelé au commit `3a9812e30a49abe70bbdb01c5c0ca1d305a7ddce`, [code](run.js) et [métriques](metrics.json). 288 scores/rejeux, 252/252 BA du parent identiques et 36 nouveaux scores dont le témoin ROUGH-WEAVE redondant par construction. 6 561 mots synthétiques, toutes huit rotations vérifiées, échange, réflexion du temps, invariance du contenu ; 3 150 / 4 056 / 0 classes modifiées par la permutation pour SPAN/TURN/ROUGH. 116 invariances de préfixe réexécutées, deux reprises V8 identiques en 31,545 s et 30,642 s, FNV-1a des agrégats `45a883aac7b0258`. La permutation WEAVE conserve l'histogramme joint des lettres et modifie uniquement leur ordre interne. Le dernier signe de rendement et la cible sont conservés. Réserve fermée.

## Résultats

BA en %, bornes appariées unilatérales 95 % en points. Le champ historique vsMatchedRotation désigne ici le témoin WEAVE. R/D : réparations/dégradations par rapport à LAST, cap : plafond rétro double support, non causal.

| Fenêtre | Bras | BA | Borne absolue | b vs LAST | b vs COUNT8 | b vs WEAVE | R/D | Cap double | Support double |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | CYCLE-SPAN | 51,067 | 47,608 | 2,448 | -8,749 | -5,835 | 109/87 | 55,958 | 363/365 |
| 2015 | CYCLE-SPAN-WEAVE | 51,656 | 47,568 | 3,393 | -9,378 | -4,611 | 54/25 | 55,958 | 363/365 |
| 2015 | CYCLE-TURN | 48,963 | 44,479 | 0,360 | -12,158 | -1,723 | 52/33 | 57,851 | 361/365 |
| 2015 | CYCLE-TURN-WEAVE | 45,635 | 40,308 | -3,906 | -15,943 | -7,917 | 63/59 | 57,636 | 363/365 |
| 2015 | CYCLE-ROUGH | 53,267 | 49,138 | 4,888 | -7,363 | 0,000 | 96/62 | 54,849 | 327/365 |
| 2015 | CYCLE-ROUGH-WEAVE | 53,267 | 49,138 | 4,888 | -7,363 | 0,000 | 96/62 | 54,849 | 327/365 |
| 2016 | CYCLE-SPAN | 50,696 | 47,274 | 0,021 | -9,116 | -0,583 | 85/91 | 55,256 | 360/366 |
| 2016 | CYCLE-SPAN-WEAVE | 46,767 | 42,623 | -3,463 | -13,789 | -8,192 | 27/27 | 54,139 | 335/366 |
| 2016 | CYCLE-TURN | 48,700 | 45,252 | -2,578 | -10,439 | -7,289 | 78/82 | 53,260 | 362/366 |
| 2016 | CYCLE-TURN-WEAVE | 51,758 | 47,917 | 1,423 | -8,491 | -1,225 | 74/70 | 55,110 | 363/366 |
| 2016 | CYCLE-ROUGH | 55,247 | 50,821 | 3,343 | -5,031 | 0,000 | 89/61 | 56,438 | 333/366 |
| 2016 | CYCLE-ROUGH-WEAVE | 55,247 | 50,821 | 3,343 | -5,031 | 0,000 | 89/61 | 56,438 | 333/366 |
| 2017 | CYCLE-SPAN | 45,734 | 42,985 | -12,137 | -8,462 | -14,486 | 92/143 | 54,999 | 364/365 |
| 2017 | CYCLE-SPAN-WEAVE | 55,676 | 52,636 | -0,100 | 0,602 | 5,653 | 26/18 | 55,720 | 364/365 |
| 2017 | CYCLE-TURN | 54,736 | 51,297 | -2,903 | -0,604 | -3,101 | 84/95 | 56,307 | 329/365 |
| 2017 | CYCLE-TURN-WEAVE | 53,234 | 49,803 | -3,027 | -1,299 | -6,520 | 39/43 | 54,692 | 358/365 |
| 2017 | CYCLE-ROUGH | 52,788 | 48,034 | -5,190 | -2,599 | 0,000 | 79/84 | 55,119 | 364/365 |
| 2017 | CYCLE-ROUGH-WEAVE | 52,788 | 48,034 | -5,190 | -2,599 | 0,000 | 79/84 | 55,119 | 364/365 |
| 2018 | CYCLE-SPAN | 47,711 | 44,932 | -12,818 | -7,822 | -6,727 | 65/92 | 56,375 | 362/365 |
| 2018 | CYCLE-SPAN-WEAVE | 50,281 | 46,906 | -10,038 | -4,746 | -1,271 | 82/103 | 58,009 | 364/365 |
| 2018 | CYCLE-TURN | 44,696 | 41,972 | -14,162 | -9,689 | -7,310 | 48/87 | 58,620 | 360/365 |
| 2018 | CYCLE-TURN-WEAVE | 47,980 | 45,263 | -11,989 | -6,704 | -0,405 | 80/106 | 55,743 | 360/365 |
| 2018 | CYCLE-ROUGH | 49,096 | 45,744 | -11,614 | -6,749 | 0,000 | 62/86 | 55,632 | 347/365 |
| 2018 | CYCLE-ROUGH-WEAVE | 49,096 | 45,744 | -11,614 | -6,749 | 0,000 | 62/86 | 55,632 | 347/365 |
| 2019 | CYCLE-SPAN | 47,399 | 43,262 | -4,157 | -8,689 | -8,943 | 32/38 | 53,316 | 363/365 |
| 2019 | CYCLE-SPAN-WEAVE | 52,069 | 47,881 | -1,073 | -3,053 | 0,248 | 32/21 | 51,436 | 339/365 |
| 2019 | CYCLE-TURN | 52,415 | 49,122 | -2,594 | -2,658 | -3,304 | 88/78 | 54,412 | 362/365 |
| 2019 | CYCLE-TURN-WEAVE | 50,374 | 46,302 | -1,369 | -5,302 | -7,185 | 36/31 | 52,917 | 363/365 |
| 2019 | CYCLE-ROUGH | 51,122 | 46,805 | -3,919 | -4,150 | 0,000 | 99/91 | 54,512 | 330/365 |
| 2019 | CYCLE-ROUGH-WEAVE | 51,122 | 46,805 | -3,919 | -4,150 | 0,000 | 99/91 | 54,512 | 330/365 |
| 2020–21 | CYCLE-SPAN | 52,363 | 50,108 | -8,695 | -4,405 | 0,322 | 189/204 | 58,168 | 727/731 |
| 2020–21 | CYCLE-SPAN-WEAVE | 49,002 | 46,357 | -11,814 | -7,110 | -6,542 | 164/204 | 57,644 | 725/731 |
| 2020–21 | CYCLE-TURN | 57,119 | 53,920 | -2,953 | 0,651 | 6,086 | 65/56 | 57,362 | 724/731 |
| 2020–21 | CYCLE-TURN-WEAVE | 46,000 | 43,235 | -16,580 | -10,987 | -16,026 | 262/338 | 57,362 | 724/731 |
| 2020–21 | CYCLE-ROUGH | 49,407 | 46,069 | -11,019 | -7,095 | 0,000 | 152/204 | 57,362 | 679/731 |
| 2020–21 | CYCLE-ROUGH-WEAVE | 49,407 | 46,069 | -11,019 | -7,095 | 0,000 | 152/204 | 57,362 | 679/731 |

| Fenêtre | Origines | Classes 0/1 | LAST ajusté | COUNT8 |
|---|---:|---:|---:|---:|
| 2015 | 365 | 177/188 | 44,059 | 55,274 |
| 2016 | 366 | 156/210 | 46,932 | 54,954 |
| 2017 | 365 | 148/217 | 53,403 | 49,180 |
| 2018 | 365 | 186/179 | 55,632 | 51,347 |
| 2019 | 365 | 177/188 | 48,995 | 50,239 |
| 2020–21 | 731 | 333/398 | 57,362 | 52,992 |

## Résultats distinctifs

- **CYCLE-TURN est le meilleur score des 36, 57,119 % en 2020–21**, contre LAST 57,362 %, COUNT8 52,992 % et WEAVE 46,000 %. Bornes +0,651 point contre COUNT8, +6,086 contre WEAVE ; MAIS −2,953 contre LAST. 121 décisions modifiées contre LAST : 65 réparations, toutes en classe hausse, et 56 dégradations, toutes en classe non-hausse. Avec 398 hausses et 333 non-hausses, rappel hausse +16,33 pp et rappel non-hausse −16,82 pp : **neuf erreurs brutes corrigées, mais BA en baisse de 0,243 pp**. La qualité par classe explique l'écart, ce n'est pas une amélioration de l'objectif. Cap double 57,362 % (724/731 origines soutenues) exactement au niveau LAST. L'écart réel–WEAVE ne se retrouve pas en 2019 (52,415 %, b−3,304) ni en 2018 (44,696 %, b−7,310) où le cap double maximal est 58,620 %.
- SPAN récent 52,363 % vs WEAVE 49,002 %, borne +0,322, mais −8,695 vs LAST et −4,405 COUNT8. La forme de la courbe ne suffit donc pas en dépit d'une différence d'ordre. ROUGH et ROUGH-WEAVE sont strictement identiques dans toutes les fenêtres (zéro décision changée entre eux) : le résultat négatif attendu confirme que la masse des incréments n'est qu'une fonction du contenu, pas de l'ordre. Ne pas annoncer six nouvelles informations.
- 9/36 bornes positives LAST, 2/36 COUNT8, 0/36 les deux ; zéro alias exact LAST mais six égalités ROUGH/WEAVE sur six fenêtres, aucune BA ni cap double ≥60. TWIN gelé 56,317 % non apparié, descriptif uniquement. Aucun gain transporté ; ne pas choisir la rotation, le découpage ou la famille sur ces fenêtres.

**Conclusion : aucune promotion.** L'ordre cyclique réel distingue le pont, sans dépasser de façon robuste le témoin local. La réserve 2022–26 reste intacte ; aucun prix ou décision individuelle publié.
