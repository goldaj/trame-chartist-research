# Apprendre la vraie réponse après chaque token J+1 : migration ordinale

**L'idée préquentielle aide certaines grammaires mais ne franchit pas le plafond.** [Protocole](PROTOCOL.md) gelé au commit 82eae832f76737abb050fe281703f721c1570f3e, code [run.js](run.js), [agrégats exhaustifs](summary.json). 24/24 témoins statiques exactement reproduits, 48 nouvelles politiques×fenêtres (8×6), 72 évaluations/rejeux, zéro nouvel alphabet. Aucune borne positive conjointe face aux témoins statiques LAST et COUNT, une seule conjointe face aux témoins mis à jour à l'identique, pas transportée.

- ORIGIN-CLOSE-ROLL365 en 2019 atteint 57,022 %, contre son statique 52,150 %, LAST-ROLL 51,005 % et COUNT-ROLL 51,055 %. Borne par rapport à son statique −0,741 pp ; contre LAST/COUNT en ligne +2,715/+1,650 pp, seul cas conjoint positif sur 48. 361/365 en support, 62R/40D face à LAST-ROLL (31/21 classe0 et31/19 classe1). Borne absolue 51,727 %. Sur 2020/21 retombe à 53,103 %, bornes −5,593 et −2,054 contre les témoins en ligne. Aucun transport.
- ORIGIN-OPEN 2020/21 : statique 47,951 % ; cumul 54,877 % (+6,926 pp, borne +2,851), roulante 55,208 % (+7,257 pp, borne +2,847). Le cumul corrige 194 cas et en abîme 166, principalement réparations classe0, dégradations classe1. Mais statique LAST 57,362 %, borne −3,648/−3,917 des politiques face à ce témoin, et LAST-EXPAND 57,362 %, LAST-ROLL 56,535 %. Le gain contre sa version statique faible ne donne pas une meilleure stratégie. ORIGIN-OPEN roulante n'a qu'une borne positive vs COUNT-ROLL +0,208 pp.
- ORIGIN-CLOSE-EXPAND récent 52,937 % vs 50,780 %, borne +0,428 contre sa version statique, mais −7,295 contre LAST ; 59R classe1/35D classe0. LAST-EXPAND conserve exactement sa décision en 2020–21 même après 731 mises à jour ; LAST-ROLL ne change que huit décisions, 1R/7D. Les mises à jour ne garantissent pas une nouvelle décision ni une amélioration.
- 6/48 bornes positives contre leur propre statique ; 0 score ≥60 %, maximum 57,362 % (alias LAST), réserve fermée. Même politique d'apprentissage indispensable comme témoin. Le passage du gel TRAIN à l'apprentissage en ligne inclut CAL dans l'état initial, donc on ne sépare pas ici l'effet CAL de l'effet des mises à jour durant DEV ; le prochain audit éventuel devra isoler un gel TRAIN+CAL pour quantifier cette part. Aucun réajustement des seuils.

| Fenêtre | Bras | BA % | Support | Borne vs propre statique pp | Borne LAST même politique | Borne COUNT même politique |
|---|---|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | — | — |
| 2015 | ORIGIN-CLOSE | 53,364 | — | — | — | — |
| 2015 | ORIGIN-OPEN | 46,102 | — | — | — | — |
| 2015 | LAST-EXPAND | 43,310 | 365 | -2,238 | 0,000 | -20,642 |
| 2015 | COUNT8-EXPAND | 56,721 | 365 | -1,893 | 4,930 | 0,000 |
| 2015 | ORIGIN-CLOSE-EXPAND | 50,023 | 365 | -8,767 | 0,279 | -13,235 |
| 2015 | ORIGIN-OPEN-EXPAND | 47,419 | 365 | -2,816 | -0,558 | -16,463 |
| 2015 | LAST-ROLL365 | 55,941 | 365 | 3,356 | 0,000 | -3,039 |
| 2015 | COUNT8-ROLL365 | 54,993 | 365 | -3,119 | -4,824 | 0,000 |
| 2015 | ORIGIN-CLOSE-ROLL365 | 53,799 | 355 | -6,053 | -5,798 | -5,574 |
| 2015 | ORIGIN-OPEN-ROLL365 | 51,091 | 354 | -3,267 | -9,421 | -8,609 |
| 2016 | LAST | 46,932 | — | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | — | — |
| 2016 | ORIGIN-CLOSE | 51,868 | — | — | — | — |
| 2016 | ORIGIN-OPEN | 46,978 | — | — | — | — |
| 2016 | LAST-EXPAND | 51,026 | 366 | -0,099 | 0,000 | -9,359 |
| 2016 | COUNT8-EXPAND | 55,256 | 366 | -1,198 | -1,693 | 0,000 |
| 2016 | ORIGIN-CLOSE-EXPAND | 50,742 | 366 | -2,996 | -5,673 | -9,238 |
| 2016 | ORIGIN-OPEN-EXPAND | 46,026 | 366 | -4,107 | -10,904 | -14,283 |
| 2016 | LAST-ROLL365 | 53,068 | 366 | -0,944 | 0,000 | -5,605 |
| 2016 | COUNT8-ROLL365 | 54,158 | 366 | -3,271 | -4,305 | 0,000 |
| 2016 | ORIGIN-CLOSE-ROLL365 | 48,388 | 358 | -8,489 | -10,288 | -10,412 |
| 2016 | ORIGIN-OPEN-ROLL365 | 50,275 | 355 | -2,998 | -7,481 | -7,204 |
| 2017 | LAST | 53,403 | — | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | — | — |
| 2017 | ORIGIN-CLOSE | 52,390 | — | — | — | — |
| 2017 | ORIGIN-OPEN | 49,136 | — | — | — | — |
| 2017 | LAST-EXPAND | 48,317 | 365 | -9,739 | 0,000 | -6,241 |
| 2017 | COUNT8-EXPAND | 49,379 | 365 | -0,684 | -5,084 | 0,000 |
| 2017 | ORIGIN-CLOSE-EXPAND | 52,251 | 365 | -1,153 | -0,851 | -1,627 |
| 2017 | ORIGIN-OPEN-EXPAND | 48,046 | 365 | -2,656 | -4,408 | -6,734 |
| 2017 | LAST-ROLL365 | 50,713 | 365 | -6,987 | 0,000 | -6,061 |
| 2017 | COUNT8-ROLL365 | 52,681 | 365 | -2,202 | -2,706 | 0,000 |
| 2017 | ORIGIN-CLOSE-ROLL365 | 47,179 | 351 | -10,614 | -7,418 | -10,943 |
| 2017 | ORIGIN-OPEN-ROLL365 | 47,889 | 365 | -5,434 | -6,694 | -10,344 |
| 2018 | LAST | 55,632 | — | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | — | — |
| 2018 | ORIGIN-CLOSE | 49,982 | — | — | — | — |
| 2018 | ORIGIN-OPEN | 51,545 | — | — | — | — |
| 2018 | LAST-EXPAND | 50,140 | 365 | -10,316 | 0,000 | -8,354 |
| 2018 | COUNT8-EXPAND | 53,218 | 365 | 0,535 | -1,738 | 0,000 |
| 2018 | ORIGIN-CLOSE-EXPAND | 51,542 | 365 | 0,254 | -4,643 | -4,623 |
| 2018 | ORIGIN-OPEN-EXPAND | 50,291 | 365 | -3,108 | -4,502 | -6,658 |
| 2018 | LAST-ROLL365 | 50,129 | 365 | -9,329 | 0,000 | -7,186 |
| 2018 | COUNT8-ROLL365 | 51,352 | 365 | -5,897 | -4,732 | 0,000 |
| 2018 | ORIGIN-CLOSE-ROLL365 | 48,184 | 351 | -6,068 | -7,147 | -9,271 |
| 2018 | ORIGIN-OPEN-ROLL365 | 49,176 | 364 | -6,397 | -4,574 | -8,605 |
| 2019 | LAST | 48,995 | — | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | — | — |
| 2019 | ORIGIN-CLOSE | 52,150 | — | — | — | — |
| 2019 | ORIGIN-OPEN | 49,663 | — | — | — | — |
| 2019 | LAST-EXPAND | 51,005 | 365 | -7,022 | 0,000 | -3,011 |
| 2019 | COUNT8-EXPAND | 50,506 | 365 | -2,001 | -4,483 | 0,000 |
| 2019 | ORIGIN-CLOSE-EXPAND | 51,901 | 365 | -1,937 | -4,351 | -2,195 |
| 2019 | ORIGIN-OPEN-EXPAND | 48,262 | 365 | -6,962 | -5,453 | -6,725 |
| 2019 | LAST-ROLL365 | 51,005 | 365 | -7,022 | 0,000 | -4,234 |
| 2019 | COUNT8-ROLL365 | 51,055 | 365 | -4,818 | -4,734 | 0,000 |
| 2019 | ORIGIN-CLOSE-ROLL365 | 57,022 | 361 | -0,741 | 2,715 | 1,650 |
| 2019 | ORIGIN-OPEN-ROLL365 | 48,113 | 365 | -9,170 | -7,481 | -8,273 |
| 2020–21 | LAST | 57,362 | — | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | — | — |
| 2020–21 | ORIGIN-CLOSE | 50,780 | — | — | — | — |
| 2020–21 | ORIGIN-OPEN | 47,951 | — | — | — | — |
| 2020–21 | LAST-EXPAND | 57,362 | 731 | 0,000 | 0,000 | 1,015 |
| 2020–21 | COUNT8-EXPAND | 53,069 | 731 | -0,397 | -7,757 | 0,000 |
| 2020–21 | ORIGIN-CLOSE-EXPAND | 52,937 | 731 | 0,428 | -7,295 | -1,758 |
| 2020–21 | ORIGIN-OPEN-EXPAND | 54,877 | 730 | 2,851 | -3,648 | -1,281 |
| 2020–21 | LAST-ROLL365 | 56,535 | 731 | -1,933 | 0,000 | 1,558 |
| 2020–21 | COUNT8-ROLL365 | 52,548 | 731 | -4,239 | -6,688 | 0,000 |
| 2020–21 | ORIGIN-CLOSE-ROLL365 | 53,103 | 711 | -1,152 | -5,593 | -2,054 |
| 2020–21 | ORIGIN-OPEN-ROLL365 | 55,208 | 702 | 2,847 | -3,152 | 0,208 |

## Contrôles
Strictement CSV épinglé, lignes1–3654 (2012–21), FNV du texte 8bc16902c74ab2e0. Exécuter `node run.js corpus_pre2022.csv` avec le texte exact borné. 135 géométries, 6561 fixtures du parent, 116 vérifications de préfixe, compteurs de classe après chaque clôture ; 48 tests de premier label modifié et de préfixe de 37 jours. Deux exécutions JS respectivement 4,276 et 4,362 secondes, résultats JSON identiques, FNV64 08395a1568d3f3e1. Le résultat de l'origine précédente est connu au moment de la clôture suivante ; les étiquettes ne sont jamais utilisées avant sa propre notation. Aucune donnée brute ni cas individuel publié, aucune transaction. TWIN 56,317 % descriptivement seulement, sans vecteurs appariés.
