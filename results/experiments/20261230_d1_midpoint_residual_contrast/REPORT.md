# Déplacement du milieu de fourchette et résidu — J+1

[Protocole](PROTOCOL.md) gelé avant calcul au commit `c5effd0abdc1fa6ee551cacf61ba80f8ef8e43bc`. [Code](run.js) et [agrégats](metrics.json). 252 évaluations/rejeux (216/216 BA du parent identiques et 36 nouveaux scores : six bras × six fenêtres). 1 225 paires géométriques bornées, invariances affines et réflexion, échange des dates et cas identique ; 6 561 mots ternaires pour le contraste dont 4 122 dont la classe diffère après rotation. Les deux autres cases du tableau midDist du code sont inutilisées, non des mesures de leurs variantes. 116 invariances de préfixe réexécutées sur tous les bras ; deux reprises V8 identiques sur les données épinglées avant 2022, 27,830 s et 27,070 s, empreinte FNV-1a des agrégats `176e6cadfd0ef9be`. Aucun prix ou vecteur de décision publié. Réserve fermée.

## Résultats chronologiques

BA en %, bornes appariées unilatérales 95 % en points, R/D = réparations/dégradations par rapport à LAST, cap = plafond rétrospectif avec double support TRAIN+CAL et repli LAST. Rotation conserve le contenu et l'activation d'origine, non permutation indépendante des labels. TWIN gelé 56,317 % descriptif seulement ; non apparié.

| Fenêtre | Bras | BA | Borne absolue | b vs LAST | b vs COUNT8 | b vs rotation appariée | R/D | Cap double | Support double |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | MID-CENTER | 51,720 | 47,654 | 2,482 | -9,973 | 0,377 | 87/59 | 56,957 | 365/365 |
| 2015 | MID-CENTER-ROT | 45,802 | 42,644 | -2,210 | -14,054 | -11,052 | 57/52 | 58,433 | 365/365 |
| 2015 | MID-RESID | 47,016 | 43,165 | -1,512 | -14,288 | -10,508 | 38/28 | 58,152 | 353/365 |
| 2015 | MID-RESID-ROT | 52,553 | 49,410 | 2,798 | -7,465 | 0,774 | 100/68 | 56,240 | 337/365 |
| 2015 | MID-CONFLICT | 49,693 | 44,043 | 0,060 | -12,417 | -12,908 | 74/53 | 57,373 | 336/365 |
| 2015 | MID-CONFLICT-ROT | 57,556 | 54,266 | 9,300 | -3,218 | 3,331 | 113/62 | 59,370 | 357/365 |
| 2016 | MID-CENTER | 49,698 | 46,076 | -2,506 | -10,188 | -4,031 | 53/49 | 54,799 | 366/366 |
| 2016 | MID-CENTER-ROT | 49,075 | 44,844 | -1,959 | -12,091 | -5,237 | 50/50 | 54,954 | 366/366 |
| 2016 | MID-RESID | 46,749 | 43,638 | -3,112 | -12,976 | -6,855 | 27/34 | 56,282 | 352/366 |
| 2016 | MID-RESID-ROT | 48,223 | 43,505 | -4,438 | -11,113 | -3,144 | 64/61 | 56,850 | 366/366 |
| 2016 | MID-CONFLICT | 43,452 | 40,333 | -7,573 | -16,249 | -6,986 | 53/69 | 57,564 | 349/366 |
| 2016 | MID-CONFLICT-ROT | 46,383 | 42,484 | -3,592 | -13,846 | -1,373 | 28/40 | 54,496 | 327/366 |
| 2017 | MID-CENTER | 53,909 | 48,995 | -4,599 | -1,091 | 0,219 | 73/75 | 57,014 | 365/365 |
| 2017 | MID-CENTER-ROT | 48,227 | 43,517 | -11,233 | -7,432 | -10,395 | 105/127 | 58,315 | 365/365 |
| 2017 | MID-RESID | 50,730 | 46,549 | -7,341 | -5,479 | -3,319 | 63/76 | 53,403 | 341/365 |
| 2017 | MID-RESID-ROT | 48,674 | 45,690 | -9,060 | -6,191 | -7,532 | 70/84 | 54,526 | 350/365 |
| 2017 | MID-CONFLICT | 53,265 | 48,119 | -5,872 | -1,476 | -2,939 | 64/66 | 58,438 | 357/365 |
| 2017 | MID-CONFLICT-ROT | 50,025 | 46,698 | -6,997 | -3,896 | -9,469 | 75/85 | 56,120 | 350/365 |
| 2018 | MID-CENTER | 49,386 | 44,089 | -12,827 | -8,322 | -12,549 | 95/118 | 55,869 | 365/365 |
| 2018 | MID-CENTER-ROT | 54,899 | 51,097 | -5,428 | -0,706 | -0,440 | 65/68 | 56,423 | 365/365 |
| 2018 | MID-RESID | 50,297 | 46,051 | -11,041 | -6,340 | -5,181 | 64/84 | 55,632 | 330/365 |
| 2018 | MID-RESID-ROT | 49,285 | 43,367 | -14,018 | -9,070 | -7,694 | 90/114 | 57,028 | 348/365 |
| 2018 | MID-CONFLICT | 54,804 | 50,658 | -5,513 | -1,088 | -1,453 | 53/56 | 56,054 | 348/365 |
| 2018 | MID-CONFLICT-ROT | 50,650 | 46,383 | -10,060 | -7,017 | -10,096 | 89/108 | 58,410 | 353/365 |
| 2019 | MID-CENTER | 47,351 | 43,806 | -5,019 | -8,478 | -5,307 | 55/60 | 56,674 | 365/365 |
| 2019 | MID-CENTER-ROT | 47,881 | 44,615 | -5,938 | -6,883 | -4,132 | 80/84 | 54,413 | 365/365 |
| 2019 | MID-RESID | 48,346 | 44,179 | -7,077 | -6,864 | -7,657 | 93/96 | 55,424 | 348/365 |
| 2019 | MID-RESID-ROT | 50,675 | 46,106 | -2,376 | -5,564 | -2,724 | 91/84 | 56,137 | 352/365 |
| 2019 | MID-CONFLICT | 52,201 | 47,036 | -1,175 | -4,246 | -4,367 | 56/45 | 57,801 | 346/365 |
| 2019 | MID-CONFLICT-ROT | 50,609 | 46,324 | -5,888 | -4,632 | -7,658 | 87/80 | 58,171 | 365/365 |
| 2020–21 | MID-CENTER | 46,067 | 43,334 | -15,684 | -10,413 | -10,094 | 219/289 | 57,362 | 731/731 |
| 2020–21 | MID-CENTER-ROT | 53,188 | 50,903 | -7,698 | -2,949 | 3,823 | 164/182 | 57,362 | 731/731 |
| 2020–21 | MID-RESID | 50,418 | 47,407 | -11,161 | -6,680 | -3,424 | 161/211 | 58,021 | 698/731 |
| 2020–21 | MID-RESID-ROT | 51,258 | 48,482 | -10,467 | -5,612 | -1,660 | 133/173 | 57,362 | 674/731 |
| 2020–21 | MID-CONFLICT | 51,087 | 48,354 | -10,542 | -5,657 | -4,195 | 161/217 | 58,376 | 686/731 |
| 2020–21 | MID-CONFLICT-ROT | 51,822 | 49,514 | -9,496 | -4,861 | -2,523 | 141/189 | 57,362 | 731/731 |

Témoins locaux :

| Fenêtre | Jours | Classes 0/1 | LAST ajusté | COUNT8 |
|---|---:|---:|---:|---:|
| 2015 | 365 | 177/188 | 44,059 | 55,274 |
| 2016 | 366 | 156/210 | 46,932 | 54,954 |
| 2017 | 365 | 148/217 | 53,403 | 49,180 |
| 2018 | 365 | 186/179 | 55,632 | 51,347 |
| 2019 | 365 | 177/188 | 48,995 | 50,239 |
| 2020–21 | 731 | 333/398 | 57,362 | 52,992 |

## Lecture

- MID-CENTER a une borne positive contre sa propre rotation en 2015 (+0,377 pp) et 2017 (+0,219 pp), mais n'est jamais supérieur avec borne positive à COUNT8 ; en 2020–21 il se renverse à **46,067 % contre 53,188 % rotation et 57,362 % LAST**. Il change 508/731 décisions (219R/289D), classe 0 68R170D, classe 1 151R119D. La baisse de rappel de la classe 0 ne se compense pas par le gain sur la classe 1. Cas de support double complet 731/731 et plafond double égal à LAST ; ni pauvreté du support ni manque d'activation n'expliquent à eux seuls ce recul.
- MID-RESID récent 50,418 %, MID-CONFLICT 51,087 %, sous LAST, COUNT8 et leur rotation, respectivement 161R211D et 161R217D. Le meilleur score des 36 est **la rotation de MID-CONFLICT en 2015, 57,556 %**, borne vs LAST +9,300 pp mais vs COUNT8 −3,218 pp. Cap double 59,370 % sur ce même bras ; cap libre 60,533 % sans support double, non causal.
- 4/36 bornes positives LAST, 0/36 COUNT8, 0/36 les deux, 0/36 exact LAST ; 0/36 BA≥60, 0/36 cap double≥60. La somme algébrique des deux composantes ne crée pas deux informations indépendantes. Les résultats écartent cette famille sous la procédure gelée ; un autre mode de regroupement doit être justifié indépendamment et non réglé ici.

**Conclusion : aucune promotion.** TWIN non reproduit ici, pas de test sur la réserve. Le contraste local d'ordre n'est pas transporté et ne produit pas un progrès fiable vers 60 %.
