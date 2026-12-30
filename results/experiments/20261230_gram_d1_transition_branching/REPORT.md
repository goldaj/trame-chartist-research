# Branchement des transitions : répétabilité locale sans gain transférable J+1

[Protocole](PROTOCOL.md) gelé au commit `c14a67573eed44c0145fc1148395ea2d5930206d` avant le calcul. [Code](run.js) · [Agrégats complets](metrics.json). 360/360 BA parent identiques, 36 nouveaux scores, 396 évaluations/rejeux (six fenêtres, six bras nouveaux chacune). Deux reprises JS strictement égales en 43.18 et 43.004 s, FNV-1a 64 `19abbc4e4f1b31e6` sur JSON compact, 6 561 mots synthétiques, distinctions face à la permutation 1854/1374/1920, 116 préfixes inchangés. Aucun accès à 2022–26, aucune décision individuelle publiée.

**2020–21 : REPEAT atteint 54,453 % vs LAST ajusté 57,362 %, COUNT8 52,992 %, témoin de même contenu 49,398 %.** La borne positive face au témoin (+2,009 pp) ne suffit pas : bornes −5,951 pp vs LAST et −1,264 vs COUNT8. 98 réparations et 103 dégradations, surtout 99 dégradations en classe 0 contre 92 réparations en classe 1. Support double 699/731, plafond par cellule 57,380 % avec réponses. AMBIG 51,571 % et LAST 47,207 % (témoin 51,846 %). Le meilleur score des 36 est REPEAT récent ; le plafond double le plus haut 58,404 % appartient à AMBIG 2015, score joué 46,723 %. Aucun plafond double ou score réel ≥60 %, 7/36 bornes positives LAST, 0 COUNT8, 0 les deux, 1 alias exact LAST.

Le calcul de branchement est sensible à l'ordre même lorsque le multiensemble et le suffixe sont conservés. L'amélioration face à ce seul témoin ne suffit pas à isoler les corrections : le repère causal minimal reste supérieur et la balance par classes se dégrade. Ne pas augmenter arbitrairement la longueur ni retoucher les bins sur ces fenêtres. Le plafond est un diagnostic utilisant les réponses, non une prévision. CUT/TWIN gelés 55,308/56,317 % non appariés à ces cohortes, pas de conclusion de rentabilité.

| Fenêtre | N | Bras | BA % | Borne absolue % | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ témoin pp | R/D vs LAST | R/D classe 0 | R/D classe 1 | Support double | Cap double % |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|
| 2015–2015 | 365 | BRANCH-REPEAT | 51,169 | 47,359 | 4,189 | -9,741 | -1,512 | 61/37 | 50/6 | 11/31 | 346 | 55,546 |
| 2015–2015 | 365 | BRANCH-REPEAT-PERM | 50,005 | 45,405 | 3,288 | -11,249 | -3,604 | 54/35 | 54/0 | 0/35 | 343 | 57,756 |
| 2015–2015 | 365 | BRANCH-AMBIG | 46,723 | 42,774 | -0,480 | -14,861 | -0,480 | 61/48 | 0/48 | 61/0 | 344 | 58,404 |
| 2015–2015 | 365 | BRANCH-AMBIG-PERM | 44,059 | 39,983 | 0,000 | -17,382 | -6,243 | 0/0 | 0/0 | 0/0 | 345 | 55,678 |
| 2015–2015 | 365 | BRANCH-LAST | 46,748 | 42,735 | -0,316 | -14,098 | -4,744 | 44/36 | 38/4 | 6/32 | 335 | 53,615 |
| 2015–2015 | 365 | BRANCH-LAST-PERM | 48,177 | 44,357 | 0,784 | -12,095 | -2,104 | 49/36 | 43/3 | 6/33 | 356 | 56,425 |
| 2016–2016 | 366 | BRANCH-REPEAT | 49,057 | 45,807 | -0,733 | -10,175 | -1,429 | 46/53 | 46/0 | 0/53 | 350 | 53,654 |
| 2016–2016 | 366 | BRANCH-REPEAT-PERM | 49,048 | 46,122 | -0,588 | -10,332 | -1,553 | 43/49 | 43/0 | 0/49 | 347 | 54,093 |
| 2016–2016 | 366 | BRANCH-AMBIG | 47,564 | 44,035 | 0,035 | -12,190 | -6,563 | 4/1 | 0/1 | 4/0 | 346 | 52,903 |
| 2016–2016 | 366 | BRANCH-AMBIG-PERM | 51,053 | 47,627 | 1,078 | -8,851 | 0,327 | 65/38 | 6/34 | 59/4 | 350 | 52,628 |
| 2016–2016 | 366 | BRANCH-LAST | 49,954 | 45,362 | 0,278 | -11,082 | -4,615 | 41/38 | 32/4 | 9/34 | 347 | 58,370 |
| 2016–2016 | 366 | BRANCH-LAST-PERM | 51,703 | 47,956 | 2,159 | -8,268 | -1,299 | 40/30 | 32/3 | 8/27 | 350 | 57,161 |
| 2017–2017 | 365 | BRANCH-REPEAT | 48,043 | 41,944 | -12,238 | -9,009 | -12,847 | 71/91 | 31/38 | 40/53 | 359 | 54,987 |
| 2017–2017 | 365 | BRANCH-REPEAT-PERM | 52,665 | 48,509 | -5,492 | -1,739 | -3,577 | 84/90 | 37/31 | 47/59 | 319 | 55,047 |
| 2017–2017 | 365 | BRANCH-AMBIG | 46,675 | 41,347 | -12,270 | -9,323 | -7,012 | 91/123 | 46/40 | 45/83 | 343 | 53,403 |
| 2017–2017 | 365 | BRANCH-AMBIG-PERM | 50,437 | 46,155 | -8,083 | -4,374 | 0,771 | 113/131 | 54/43 | 59/88 | 350 | 53,403 |
| 2017–2017 | 365 | BRANCH-LAST | 53,003 | 49,030 | -4,178 | -1,543 | -0,473 | 52/57 | 22/15 | 30/42 | 335 | 55,799 |
| 2017–2017 | 365 | BRANCH-LAST-PERM | 50,269 | 46,421 | -7,240 | -4,548 | -6,036 | 52/67 | 23/20 | 29/47 | 342 | 55,493 |
| 2018–2018 | 365 | BRANCH-REPEAT | 50,161 | 45,938 | -10,083 | -5,901 | -3,157 | 60/80 | 31/42 | 29/38 | 334 | 56,612 |
| 2018–2018 | 365 | BRANCH-REPEAT-PERM | 49,734 | 45,656 | -10,833 | -5,391 | -3,722 | 79/100 | 45/42 | 34/58 | 352 | 55,900 |
| 2018–2018 | 365 | BRANCH-AMBIG | 52,148 | 47,928 | -7,999 | -3,836 | -2,518 | 38/51 | 20/34 | 18/17 | 352 | 56,259 |
| 2018–2018 | 365 | BRANCH-AMBIG-PERM | 51,310 | 48,481 | -8,514 | -3,917 | -4,399 | 40/56 | 21/35 | 19/21 | 346 | 55,632 |
| 2018–2018 | 365 | BRANCH-LAST | 45,517 | 41,733 | -13,722 | -9,844 | -5,383 | 42/79 | 19/40 | 23/39 | 353 | 57,181 |
| 2018–2018 | 365 | BRANCH-LAST-PERM | 45,017 | 41,276 | -16,262 | -11,552 | -5,747 | 96/134 | 60/60 | 36/74 | 346 | 56,073 |
| 2019–2019 | 365 | BRANCH-REPEAT | 50,604 | 46,940 | -3,130 | -4,702 | -3,260 | 59/55 | 46/13 | 13/42 | 362 | 54,093 |
| 2019–2019 | 365 | BRANCH-REPEAT-PERM | 51,071 | 47,409 | -3,855 | -3,692 | -2,065 | 90/83 | 49/36 | 41/47 | 351 | 53,660 |
| 2019–2019 | 365 | BRANCH-AMBIG | 52,213 | 49,608 | -1,271 | -2,297 | -2,593 | 75/67 | 69/3 | 6/64 | 344 | 54,293 |
| 2019–2019 | 365 | BRANCH-AMBIG-PERM | 49,941 | 46,198 | -6,021 | -5,007 | -6,637 | 126/123 | 67/58 | 59/65 | 353 | 51,717 |
| 2019–2019 | 365 | BRANCH-LAST | 50,221 | 46,510 | -5,337 | -3,971 | 2,947 | 85/83 | 61/19 | 24/64 | 313 | 52,852 |
| 2019–2019 | 365 | BRANCH-LAST-PERM | 43,543 | 40,747 | -10,413 | -10,285 | -10,188 | 46/66 | 21/29 | 25/37 | 344 | 56,258 |
| 2020–2021 | 731 | BRANCH-REPEAT | 54,453 | 51,196 | -5,951 | -1,264 | 2,009 | 98/103 | 6/99 | 92/4 | 699 | 57,380 |
| 2020–2021 | 731 | BRANCH-REPEAT-PERM | 49,398 | 46,130 | -12,002 | -6,965 | -8,316 | 141/196 | 52/95 | 89/101 | 693 | 57,448 |
| 2020–2021 | 731 | BRANCH-AMBIG | 51,571 | 48,268 | -8,893 | -5,846 | -1,891 | 90/132 | 38/59 | 52/73 | 696 | 57,362 |
| 2020–2021 | 731 | BRANCH-AMBIG-PERM | 51,319 | 48,454 | -9,100 | -5,173 | -2,286 | 94/138 | 38/59 | 56/79 | 693 | 57,362 |
| 2020–2021 | 731 | BRANCH-LAST | 47,207 | 44,621 | -14,310 | -9,916 | -8,243 | 112/186 | 53/88 | 59/98 | 707 | 57,754 |
| 2020–2021 | 731 | BRANCH-LAST-PERM | 51,846 | 48,568 | -8,705 | -5,297 | 0,604 | 114/154 | 48/68 | 66/86 | 712 | 57,779 |
