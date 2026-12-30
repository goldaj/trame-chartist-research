# Variation de position de clôture relative aux pairs — J+1

[Protocole](PROTOCOL.md) initial gelé au commit `d8ecd720be8e6a5e000f4b06256f7bf0ed70fa61`. Correction strictement technique au commit `61c96ff90e4f76f4bd3b796d0944bdf073c6c481`: la nouvelle variable `own` masquait le témoin OWN-CHANGE. Premier rejeu 272/280 BA parent, 8 écarts uniquement à cette position ; exclu du compteur et de l'interprétation. Pas de modification des nouvelles fonctions, données, graines, seuils ni critères. Après renommage, **280/280 BA parent identiques**, 48 nouveaux scores, total 328 évaluations/rejeux valides. Deux reprises corrigées 16,686 s et 16,878 s (un thread), octets identiques SHA-256 `fff5a4a2961c426a45f3dea1be1ad5ba6e28d04e482de9cb50ce481ef6fdb621`. [Code](run.py) · [Agrégats compacts](metrics.json) (les 48 nouveaux résultats complets, témoins, BA des 280 reprises, métadonnées et contrôles ; le hash désigne la sortie complète du code, pas ce résumé). 16 SHA sources vérifiés, 6 561 nouvelles fixtures dont 2 592/3 348/3 924 différences de statistique brute par rotation, 188 préfixes. TRAIN 148 jours. Aucune donnée hors période autorisée ni résultat individuel publié. Aucun CUT/TWIN apparié, réserve fermée.

## Résultats

BA en %, bornes appariées unilatérales 95 % en points. Cap : plafond rétro sur cellules supportées TRAIN avec repli LAST. R/D : réparations/dégradations par rapport à LAST.

| Actif | Période | Bras | BA | b vs LAST | b vs COUNT | b vs rotation | R/D | Cap | Support |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | LOC-DRIFT | 51,569 | -3,548 | -3,985 | -0,392 | 54/53 | 53,600 | 324/365 |
| BTC | 2019 | LOC-DRIFT-ROT | 47,961 | -6,057 | -6,914 | -8,013 | 25/38 | 54,476 | 347/365 |
| BTC | 2019 | LOC-DRIFT-ALIGN | 51,005 | 0,000 | -3,619 | -2,523 | 0/0 | 51,594 | 298/365 |
| BTC | 2019 | LOC-DRIFT-ALIGN-ROT | 51,334 | -1,978 | -3,158 | -1,978 | 36/37 | 52,334 | 307/365 |
| BTC | 2019 | LOC-DRIFT-HALF | 48,362 | -6,946 | -7,665 | -1,661 | 42/52 | 52,388 | 257/365 |
| BTC | 2019 | LOC-DRIFT-HALF-ROT | 45,037 | -9,028 | -10,281 | -7,784 | 9/32 | 55,390 | 303/365 |
| BTC | 2020–21 | LOC-DRIFT | 55,361 | -5,140 | -4,813 | -1,565 | 92/105 | 57,362 | 656/731 |
| BTC | 2020–21 | LOC-DRIFT-ROT | 54,225 | -5,284 | -5,669 | -3,864 | 36/68 | 58,036 | 707/731 |
| BTC | 2020–21 | LOC-DRIFT-ALIGN | 57,362 | 0,000 | -2,303 | 0,417 | 0/0 | 57,362 | 637/731 |
| BTC | 2020–21 | LOC-DRIFT-ALIGN-ROT | 54,684 | -5,075 | -5,228 | -5,075 | 65/99 | 57,362 | 565/731 |
| BTC | 2020–21 | LOC-DRIFT-HALF | 53,550 | -6,817 | -6,729 | -5,146 | 68/96 | 57,362 | 483/731 |
| BTC | 2020–21 | LOC-DRIFT-HALF-ROT | 55,708 | -3,302 | -4,272 | -0,890 | 35/55 | 58,413 | 607/731 |
| ETH | 2019 | LOC-DRIFT | 56,510 | 0,000 | 0,528 | -0,115 | 0/0 | 56,754 | 276/365 |
| ETH | 2019 | LOC-DRIFT-ROT | 54,757 | -3,804 | -1,513 | -3,804 | 17/22 | 56,510 | 295/365 |
| ETH | 2019 | LOC-DRIFT-ALIGN | 56,510 | 0,000 | 0,528 | 0,000 | 0/0 | 56,510 | 343/365 |
| ETH | 2019 | LOC-DRIFT-ALIGN-ROT | 56,510 | 0,000 | 0,528 | 0,000 | 0/0 | 56,510 | 200/365 |
| ETH | 2019 | LOC-DRIFT-HALF | 51,209 | -10,606 | -6,199 | -10,255 | 71/92 | 56,959 | 321/365 |
| ETH | 2019 | LOC-DRIFT-HALF-ROT | 55,725 | -2,624 | -0,195 | -0,840 | 14/18 | 57,138 | 311/365 |
| ETH | 2020–21 | LOC-DRIFT | 55,271 | 0,000 | -4,131 | -0,187 | 0/0 | 55,271 | 606/731 |
| ETH | 2020–21 | LOC-DRIFT-ROT | 54,081 | -2,671 | -5,376 | -2,671 | 29/45 | 55,271 | 642/731 |
| ETH | 2020–21 | LOC-DRIFT-ALIGN | 55,271 | 0,000 | -4,131 | 0,000 | 0/0 | 55,271 | 636/731 |
| ETH | 2020–21 | LOC-DRIFT-ALIGN-ROT | 55,271 | 0,000 | -4,131 | 0,000 | 0/0 | 55,271 | 380/731 |
| ETH | 2020–21 | LOC-DRIFT-HALF | 49,014 | -10,726 | -12,306 | -8,483 | 165/198 | 55,271 | 647/731 |
| ETH | 2020–21 | LOC-DRIFT-HALF-ROT | 52,896 | -4,523 | -7,223 | -0,787 | 42/50 | 55,271 | 633/731 |
| XRP | 2019 | LOC-DRIFT | 54,118 | -7,010 | -4,975 | -5,060 | 51/58 | 58,100 | 307/365 |
| XRP | 2019 | LOC-DRIFT-ROT | 54,811 | -5,490 | -5,638 | -3,463 | 8/22 | 58,529 | 356/365 |
| XRP | 2019 | LOC-DRIFT-ALIGN | 58,100 | 0,000 | -1,278 | 4,154 | 0/0 | 58,100 | 292/365 |
| XRP | 2019 | LOC-DRIFT-ALIGN-ROT | 47,164 | -18,478 | -17,251 | -18,478 | 88/123 | 58,363 | 257/365 |
| XRP | 2019 | LOC-DRIFT-HALF | 57,655 | -3,537 | -3,773 | -1,812 | 29/35 | 60,573 | 285/365 |
| XRP | 2019 | LOC-DRIFT-HALF-ROT | 55,128 | -5,396 | -4,481 | -6,847 | 32/38 | 59,517 | 278/365 |
| XRP | 2020–21 | LOC-DRIFT | 52,401 | -7,585 | -6,801 | -5,548 | 92/136 | 56,684 | 572/731 |
| XRP | 2020–21 | LOC-DRIFT-ROT | 54,123 | -4,445 | -4,328 | -1,622 | 44/57 | 56,684 | 697/731 |
| XRP | 2020–21 | LOC-DRIFT-ALIGN | 56,684 | 0,000 | -1,261 | 3,287 | 0/0 | 56,684 | 620/731 |
| XRP | 2020–21 | LOC-DRIFT-ALIGN-ROT | 49,384 | -11,962 | -10,266 | -11,962 | 162/218 | 56,684 | 482/731 |
| XRP | 2020–21 | LOC-DRIFT-HALF | 54,188 | -5,136 | -4,706 | -2,660 | 68/78 | 57,638 | 532/731 |
| XRP | 2020–21 | LOC-DRIFT-HALF-ROT | 53,392 | -5,827 | -5,195 | -4,123 | 47/78 | 56,684 | 539/731 |
| LTC | 2019 | LOC-DRIFT | 53,048 | -2,733 | -5,352 | -9,015 | 14/16 | 53,709 | 231/365 |
| LTC | 2019 | LOC-DRIFT-ROT | 56,479 | -2,417 | -2,756 | -2,429 | 80/69 | 58,536 | 331/365 |
| LTC | 2019 | LOC-DRIFT-ALIGN | 53,709 | 0,000 | -3,429 | 0,906 | 0/0 | 53,709 | 318/365 |
| LTC | 2019 | LOC-DRIFT-ALIGN-ROT | 50,390 | -6,173 | -7,170 | -6,173 | 35/46 | 55,908 | 236/365 |
| LTC | 2019 | LOC-DRIFT-HALF | 53,709 | 0,000 | -3,429 | -4,001 | 0/0 | 56,577 | 313/365 |
| LTC | 2019 | LOC-DRIFT-HALF-ROT | 54,099 | -3,315 | -4,437 | -3,315 | 55/53 | 57,012 | 268/365 |
| LTC | 2020–21 | LOC-DRIFT | 54,358 | -0,535 | 0,259 | -0,017 | 47/44 | 55,935 | 524/731 |
| LTC | 2020–21 | LOC-DRIFT-ROT | 51,194 | -5,052 | -3,592 | -6,508 | 112/132 | 54,162 | 616/731 |
| LTC | 2020–21 | LOC-DRIFT-ALIGN | 53,245 | 0,000 | -0,458 | 0,242 | 0/0 | 53,245 | 647/731 |
| LTC | 2020–21 | LOC-DRIFT-ALIGN-ROT | 50,301 | -5,598 | -4,585 | -5,598 | 78/110 | 55,173 | 566/731 |
| LTC | 2020–21 | LOC-DRIFT-HALF | 53,245 | 0,000 | -0,458 | 0,281 | 0/0 | 53,515 | 592/731 |
| LTC | 2020–21 | LOC-DRIFT-HALF-ROT | 49,933 | -6,247 | -4,970 | -6,247 | 96/123 | 53,277 | 543/731 |

| Actif | Période | LAST | COUNT |
|---|---|---:|---:|
| BTC | 2019 | 51,005 | 51,651 |
| BTC | 2020–21 | 57,362 | 57,365 |
| ETH | 2019 | 56,510 | 52,652 |
| ETH | 2020–21 | 55,271 | 57,356 |
| XRP | 2019 | 58,100 | 56,267 |
| XRP | 2020–21 | 56,684 | 55,998 |
| LTC | 2019 | 53,709 | 54,557 |
| LTC | 2020–21 | 53,245 | 51,372 |

## Interprétation et décision

- **BTC, alignement :** LOC-DRIFT-ALIGN reproduit strictement LAST dans les deux fenêtres (51,005 et 57,362 %, aucune décision changée). En 2020–21 la borne contre rotation est +0,417 point, seulement parce que le témoin tourné fait moins bien (54,684 %). Support 637/731 et cap 57,362 %. Les données ne démontrent donc pas d'information directionnelle exploitable. LOC-DRIFT réel récent 55,361 %, 92R105D (classe 0 35R50D, classe 1 57R55D), b−5,140 LAST et−4,813 COUNT, cap égal à LAST. LOC-DRIFT-HALF 53,550 %, 68R96D, sous rotation 55,708 %.
- **Autres actifs :** XRP-ALIGN 2019 est le meilleur score 58,100 %, identique à LAST, b+4,154 point vs rotation qui échoue à 47,164 %. Même alias en 2020–21, 56,684 %. XRP-HALF 2019 seul cap supporté ≥60 (60,573 %, 285/365), réel 57,655 %, 29R35D, b−3,537 LAST,−3,773 COUNT,−1,812 rotation ; récent 54,188 % contre LAST 56,684, cap57,638 %. Pas de signe d'un chemin causal vers ce plafond ; ne pas sélectionner cet actif ou échantillon après coup.
- 0/48 bornes positives LAST, 4/48 COUNT, 0/48 les deux, 14 alias LAST, 0/48 BA≥60 %. Un vrai score peut battre un placebo par détérioration du placebo sans rien ajouter au témoin simple. La variation de la position de clôture relative n'a pas transporté de gain et ne doit pas être promue ni optimisée sur ces fenêtres.

**Conclusion : famille non retenue.** Les scores 2019 et 2020–21 sont exploratoires ; l'objectif TRAME 60 % BTC n'est pas confirmé. Aucun conseil de rentabilité.
