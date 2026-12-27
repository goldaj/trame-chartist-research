# Grammaire de traversée des niveaux de mémoire J+1

Protocole préalable [de58ac4](https://github.com/goldaj/trame-chartist-research/commit/de58ac4d32ef0e817a53ff97c066289c1bd6b0d1). 42 ajustements, même support de 65 jours entre bras. Fixture traversée, invariance échelle et sens, insensibilité au futur : PASS. Deux calculs identiques. Source historique Bitstamp bornée, aucune réserve. Seuil des terciles de MAG : égalité attribuée au bin supérieur, comme dans le code ; franchissement de niveau strictement intérieur, bords exclus.

| Fenêtre | TRAIN | TEST | Bras | BA % | Borne basse Δ LAST pp | Changements | Réparations / dommages |
|---|---:|---:|---|---:|---:|---:|---:|
| 2015–2015 | 1030 | 365 | LAST | 44.059 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1030 | 365 | MAG | 46.598 | 0.263 | 75 | 41/34 |
| 2015–2015 | 1030 | 365 | CROSS | 44.622 | -1.617 | 35 | 18/17 |
| 2015–2015 | 1030 | 365 | AGE | 48.625 | 1.332 | 138 | 76/62 |
| 2015–2015 | 1030 | 365 | CROSS-AGE | 44.706 | -1.791 | 58 | 30/28 |
| 2015–2015 | 1030 | 365 | LAG | 46.600 | 0.348 | 42 | 25/17 |
| 2015–2015 | 1030 | 365 | DENSITY | 47.216 | -0.173 | 97 | 54/43 |
| 2016–2016 | 1395 | 366 | LAST | 46.932 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1395 | 366 | MAG | 51.062 | 0.515 | 90 | 49/41 |
| 2016–2016 | 1395 | 366 | CROSS | 47.537 | -4.489 | 166 | 77/89 |
| 2016–2016 | 1395 | 366 | AGE | 46.355 | -5.534 | 154 | 68/86 |
| 2016–2016 | 1395 | 366 | CROSS-AGE | 47.033 | -5.644 | 185 | 87/98 |
| 2016–2016 | 1395 | 366 | LAG | 49.689 | 0.589 | 43 | 24/19 |
| 2016–2016 | 1395 | 366 | DENSITY | 49.670 | -0.966 | 132 | 65/67 |
| 2017–2017 | 1761 | 365 | LAST | 46.597 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1761 | 365 | MAG | 51.851 | -0.786 | 267 | 147/120 |
| 2017–2017 | 1761 | 365 | CROSS | 46.844 | -5.241 | 149 | 79/70 |
| 2017–2017 | 1761 | 365 | AGE | 44.911 | -5.584 | 113 | 61/52 |
| 2017–2017 | 1761 | 365 | CROSS-AGE | 46.891 | -4.056 | 178 | 95/83 |
| 2017–2017 | 1761 | 365 | LAG | 48.983 | -2.716 | 184 | 110/74 |
| 2017–2017 | 1761 | 365 | DENSITY | 47.003 | -6.209 | 205 | 119/86 |
| 2018–2018 | 2126 | 365 | LAST | 44.368 | 0.000 | 0 | 0/0 |
| 2018–2018 | 2126 | 365 | MAG | 47.057 | -2.406 | 112 | 61/51 |
| 2018–2018 | 2126 | 365 | CROSS | 46.861 | -1.082 | 93 | 51/42 |
| 2018–2018 | 2126 | 365 | AGE | 48.264 | -2.413 | 211 | 113/98 |
| 2018–2018 | 2126 | 365 | CROSS-AGE | 47.288 | -1.940 | 122 | 66/56 |
| 2018–2018 | 2126 | 365 | LAG | 46.246 | -1.326 | 108 | 58/50 |
| 2018–2018 | 2126 | 365 | DENSITY | 44.917 | -2.778 | 98 | 50/48 |
| 2019–2019 | 2491 | 365 | LAST | 51.005 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2491 | 365 | MAG | 51.639 | -5.715 | 184 | 94/90 |
| 2019–2019 | 2491 | 365 | CROSS | 55.429 | -3.753 | 224 | 121/103 |
| 2019–2019 | 2491 | 365 | AGE | 53.663 | -4.259 | 165 | 87/78 |
| 2019–2019 | 2491 | 365 | CROSS-AGE | 52.886 | -5.692 | 177 | 93/84 |
| 2019–2019 | 2491 | 365 | LAG | 52.838 | -5.558 | 184 | 97/87 |
| 2019–2019 | 2491 | 365 | DENSITY | 57.373 | -0.121 | 203 | 114/89 |
| 2020–2021 | 2856 | 731 | LAST | 57.362 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2856 | 731 | MAG | 49.027 | -13.303 | 472 | 208/264 |
| 2020–2021 | 2856 | 731 | CROSS | 50.191 | -11.594 | 432 | 198/234 |
| 2020–2021 | 2856 | 731 | AGE | 50.918 | -10.998 | 347 | 146/201 |
| 2020–2021 | 2856 | 731 | CROSS-AGE | 48.086 | -14.123 | 519 | 230/289 |
| 2020–2021 | 2856 | 731 | LAG | 48.784 | -12.192 | 371 | 166/205 |
| 2020–2021 | 2856 | 731 | DENSITY | 47.795 | -13.675 | 382 | 166/216 |

2020/21 : 240 jours sans niveau ancien traversé, 305 avec 1–3, 186 avec ≥4 ; les tokens ne sont donc pas rares. Cependant LAST 57,362 %, MAG 49,027 %, CROSS 50,191 %, AGE 50,918 %, CROSS-AGE 48,086 %. DENSITY 47,795 %. Tous les bras modifient effectivement le témoin mais détériorent la BA. En 2019, CROSS 55,429 %, DENSITY 57,373 % contre LAST 51,005 % ; même le témoin densité possède une borne basse négative (−0,121 point) et l'effet s'inverse en 2020/21. En 2015, AGE 48,625 % contre 44,059 % ; comparaison à une orientation très mauvaise, pas précision utile. Le retrait des 57 premières origines pour fixer le support fait également basculer le LAST 2016 de 53,068 % (lot récence) à 46,932 % ici et 2018 de 55,632 à 44,368 %. Les comparaisons entre lots doivent fixer exactement TRAIN et TEST.

L'âge et le nombre de clôtures traversées apportent de l'information de représentation différente, sans gain de direction confirmé. Ne pas chercher de nouveaux seuils de nombre ou d'âge sur ces dates. Comparaisons au témoin MAG dans metrics.json. Reproduction Node.js `node runner.js <CSV borné>`. Aucune prévision unitaire, poids, prix ni donnée réserve publiés ; pas de promotion, TWIN non apparié.
