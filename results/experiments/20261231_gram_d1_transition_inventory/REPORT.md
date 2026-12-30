# Inventaire des transitions entre demi-fenêtres : amélioration locale, pas de transport

[Protocole](PROTOCOL.md) gelé avant calcul au commit `94354cd8886ad577dacc4b1a70f2af98d2f5bb91`. [Code](run.js) · [Agrégats](metrics.json). 396/396 BA parent identiques, 36 nouveaux scores, 432 évaluations/rejeux. 6 561 mots synthétiques, distinctions 2562/3222/3546 face à la permutation, 116 préfixes inchangés. Deux exécutions JS identiques 41.671 et 41.605 s, FNV-1a 64 `2c3e087182e96468` sur JSON compact, aucune réserve ni prévision unitaire publiée.

**2019 : ADDED 56,308 % vs LAST 48,995 %, COUNT8 50,239 %, permutation 45,455 %.** 117 réparations /90 dégradations (cl0 60/52, cl1 57/38), bornes basses +0,218 pp LAST, +1,440 COUNT, +5,561 permutation. Support double 365/365, cap57,606 %. C'est une différence locale sur période déjà explorée, non une confirmation indépendante. **2020–21 : ADDED 51,871 % vs LAST57,362 COUNT52,992**, 71R119D (cl0 50R28D, cl1 21R91D), b−8,445 LAST/−4,441 COUNT, +0,175 permutation48,320. Le même mécanisme ne transporte pas la qualité de correction. LOST récent 56,084 %, 40R49D, b−3,733 LAST/−.109 COUNT malgré +2,531 pp permutation49,797. BRIDGE 53,574 %. Max cap58,621 % pour BRIDGE-PERM récent (score joué50,740). Sur 36 : 2 bornes positives LAST, 2 COUNT, 1 les deux (ADDED 2019), zéro alias et zéro cap double ou BA ≥60 %. Toutes les cellules récentes ont double support.

Cette séparation des transitions nouvelles et disparues produit bien des codes sensibles à l'ordre à contenu constant, mais l'effet local de 2019 disparaît dans la fenêtre suivante. Ne pas retoucher les bins, la longueur ou le seuil sur les mêmes dates, et ne pas assimiler supériorité au témoin à gain sur LAST. Les références CUT/TWIN gelées ne sont pas appariées ici. Aucune promotion ni rentabilité déduite.

| Fenêtre | N | Bras | BA % | Borne absolue % | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ permutation pp | R/D vs LAST | R/D classe 0 | R/D classe 1 | Support double | Cap double % |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|
| 2015–2015 | 365 | INVENTORY-ADDED | 45,820 | 40,986 | -2,994 | -15,098 | -4,421 | 55/49 | 27/17 | 28/32 | 342 | 55,264 |
| 2015–2015 | 365 | INVENTORY-ADDED-PERM | 45,770 | 40,508 | -0,840 | -16,098 | -4,200 | 36/30 | 22/15 | 14/15 | 350 | 55,208 |
| 2015–2015 | 365 | INVENTORY-LOST | 44,289 | 41,483 | -2,585 | -15,970 | -7,652 | 30/31 | 30/0 | 0/31 | 365 | 55,941 |
| 2015–2015 | 365 | INVENTORY-LOST-PERM | 47,944 | 43,890 | -0,146 | -12,798 | -0,146 | 68/56 | 57/15 | 11/41 | 365 | 57,253 |
| 2015–2015 | 365 | INVENTORY-BRIDGE | 47,961 | 44,550 | 0,965 | -12,631 | -0,358 | 43/31 | 43/0 | 0/31 | 365 | 56,524 |
| 2015–2015 | 365 | INVENTORY-BRIDGE-PERM | 45,703 | 41,506 | -0,018 | -15,579 | -4,723 | 19/14 | 19/0 | 0/14 | 365 | 55,941 |
| 2016–2016 | 366 | INVENTORY-ADDED | 49,863 | 45,903 | -0,286 | -10,275 | -5,620 | 40/36 | 29/5 | 11/31 | 366 | 55,339 |
| 2016–2016 | 366 | INVENTORY-ADDED-PERM | 49,423 | 45,252 | -2,729 | -10,835 | -7,212 | 80/82 | 50/14 | 30/68 | 366 | 56,548 |
| 2016–2016 | 366 | INVENTORY-LOST | 49,679 | 46,175 | -1,539 | -10,676 | -3,763 | 59/53 | 33/17 | 26/36 | 366 | 55,485 |
| 2016–2016 | 366 | INVENTORY-LOST-PERM | 48,855 | 45,266 | -1,905 | -10,908 | -5,531 | 36/30 | 15/9 | 21/21 | 366 | 54,103 |
| 2016–2016 | 366 | INVENTORY-BRIDGE | 45,623 | 42,192 | -4,322 | -14,874 | -7,836 | 13/23 | 13/0 | 0/23 | 366 | 55,559 |
| 2016–2016 | 366 | INVENTORY-BRIDGE-PERM | 49,744 | 46,238 | -0,248 | -9,616 | 1,019 | 31/23 | 18/7 | 13/16 | 366 | 56,300 |
| 2017–2017 | 365 | INVENTORY-ADDED | 47,288 | 42,143 | -12,109 | -8,195 | -7,498 | 104/138 | 52/36 | 52/102 | 365 | 56,167 |
| 2017–2017 | 365 | INVENTORY-ADDED-PERM | 48,624 | 44,416 | -9,322 | -7,623 | -5,002 | 61/92 | 40/18 | 21/74 | 365 | 55,796 |
| 2017–2017 | 365 | INVENTORY-LOST | 48,329 | 45,877 | -9,414 | -5,199 | -11,032 | 115/158 | 76/31 | 39/127 | 349 | 54,204 |
| 2017–2017 | 365 | INVENTORY-LOST-PERM | 55,611 | 51,743 | -1,910 | 0,905 | 3,038 | 75/85 | 56/14 | 19/71 | 365 | 55,963 |
| 2017–2017 | 365 | INVENTORY-BRIDGE | 44,813 | 41,541 | -13,284 | -10,074 | -12,122 | 92/147 | 67/29 | 25/118 | 365 | 55,354 |
| 2017–2017 | 365 | INVENTORY-BRIDGE-PERM | 51,252 | 47,741 | -7,005 | -3,150 | 1,002 | 131/145 | 61/51 | 70/94 | 365 | 56,349 |
| 2018–2018 | 365 | INVENTORY-ADDED | 51,110 | 47,083 | -9,144 | -4,783 | -6,748 | 62/78 | 37/32 | 25/46 | 365 | 55,863 |
| 2018–2018 | 365 | INVENTORY-ADDED-PERM | 53,630 | 50,135 | -7,546 | -2,169 | -1,448 | 95/101 | 63/32 | 32/69 | 365 | 56,295 |
| 2018–2018 | 365 | INVENTORY-LOST | 52,792 | 49,068 | -7,587 | -2,606 | -5,348 | 47/56 | 39/8 | 8/48 | 365 | 56,216 |
| 2018–2018 | 365 | INVENTORY-LOST-PERM | 52,349 | 47,286 | -10,175 | -5,727 | -6,141 | 104/115 | 65/45 | 39/70 | 354 | 55,632 |
| 2018–2018 | 365 | INVENTORY-BRIDGE | 52,000 | 47,943 | -6,532 | -3,955 | -6,463 | 26/39 | 17/17 | 9/22 | 365 | 57,318 |
| 2018–2018 | 365 | INVENTORY-BRIDGE-PERM | 54,019 | 50,751 | -5,225 | -0,736 | -2,651 | 37/43 | 16/22 | 21/21 | 365 | 56,802 |
| 2019–2019 | 365 | INVENTORY-ADDED | 56,308 | 51,618 | 0,218 | 1,440 | 5,561 | 117/90 | 60/52 | 57/38 | 365 | 57,606 |
| 2019–2019 | 365 | INVENTORY-ADDED-PERM | 45,455 | 43,028 | -7,582 | -9,561 | -15,588 | 42/55 | 23/28 | 19/27 | 365 | 58,288 |
| 2019–2019 | 365 | INVENTORY-LOST | 47,875 | 43,863 | -7,856 | -7,583 | -8,437 | 94/102 | 76/15 | 18/87 | 347 | 55,626 |
| 2019–2019 | 365 | INVENTORY-LOST-PERM | 51,103 | 46,716 | -2,744 | -5,473 | -1,887 | 66/60 | 48/17 | 18/43 | 365 | 54,412 |
| 2019–2019 | 365 | INVENTORY-BRIDGE | 51,815 | 48,326 | -2,299 | -3,685 | -0,667 | 100/93 | 76/18 | 24/75 | 365 | 53,297 |
| 2019–2019 | 365 | INVENTORY-BRIDGE-PERM | 47,645 | 44,090 | -6,606 | -7,463 | -9,155 | 84/91 | 58/27 | 26/64 | 365 | 54,945 |
| 2020–2021 | 731 | INVENTORY-ADDED | 51,871 | 48,707 | -8,445 | -4,441 | 0,175 | 71/119 | 50/28 | 21/91 | 731 | 57,362 |
| 2020–2021 | 731 | INVENTORY-ADDED-PERM | 48,320 | 44,750 | -12,855 | -8,605 | -7,217 | 164/235 | 88/93 | 76/142 | 731 | 57,362 |
| 2020–2021 | 731 | INVENTORY-LOST | 56,084 | 53,277 | -3,733 | -0,109 | 2,531 | 40/49 | 19/25 | 21/24 | 731 | 57,362 |
| 2020–2021 | 731 | INVENTORY-LOST-PERM | 49,797 | 47,056 | -11,985 | -7,637 | -10,065 | 209/270 | 108/104 | 101/166 | 731 | 58,202 |
| 2020–2021 | 731 | INVENTORY-BRIDGE | 53,574 | 50,112 | -6,831 | -3,335 | -1,052 | 95/115 | 30/82 | 65/33 | 731 | 57,721 |
| 2020–2021 | 731 | INVENTORY-BRIDGE-PERM | 50,740 | 47,935 | -9,689 | -5,126 | -6,659 | 87/128 | 17/77 | 70/51 | 731 | 58,621 |
