# Récence asymétrique par classe J+1 — résultat négatif

Protocole préalable [1fe6ef1](https://github.com/goldaj/trame-chartist-research/commit/1fe6ef1e07429b10b6dd445325384153644fe315). 72 ajustements, deux alphabets, six pondérations, six fenêtres chronologiques. Fixture de normalisation, échange des classes, parité compte brut : PASS. Deux calculs identiques. Données Bitstamp D1 publiques épinglées, seules lignes 1–3654. Aucun résultat de la réserve.

| Fenêtre | TRAIN | TEST | Bras | BA % | Δ LAST pp | Borne basse pp | Changements | Réparations / dommages |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| 2015–2015 | 1087 | 365 | LAST-NONE | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | LAST-SYM365 | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | LAST-SYM730 | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | LAST-RECENT0 | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | LAST-RECENT1 | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | LAST-MIX365730 | 44.059 | 0.000 | 0.000 | 0 | 0/0 |
| 2015–2015 | 1087 | 365 | BAGLAST-NONE | 56.571 | 12.512 | 5.920 | 248 | 146/102 |
| 2015–2015 | 1087 | 365 | BAGLAST-SYM365 | 59.098 | 15.039 | 8.308 | 274 | 164/110 |
| 2015–2015 | 1087 | 365 | BAGLAST-SYM730 | 56.571 | 12.512 | 5.920 | 248 | 146/102 |
| 2015–2015 | 1087 | 365 | BAGLAST-RECENT0 | 54.357 | 10.299 | 5.132 | 190 | 112/78 |
| 2015–2015 | 1087 | 365 | BAGLAST-RECENT1 | 57.950 | 13.891 | 7.979 | 247 | 148/99 |
| 2015–2015 | 1087 | 365 | BAGLAST-MIX365730 | 54.590 | 10.532 | 5.390 | 185 | 110/75 |
| 2016–2016 | 1452 | 366 | LAST-NONE | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | LAST-SYM365 | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | LAST-SYM730 | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | LAST-RECENT0 | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | LAST-RECENT1 | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | LAST-MIX365730 | 53.068 | 0.000 | 0.000 | 0 | 0/0 |
| 2016–2016 | 1452 | 366 | BAGLAST-NONE | 55.256 | 2.189 | -3.195 | 141 | 77/64 |
| 2016–2016 | 1452 | 366 | BAGLAST-SYM365 | 55.256 | 2.189 | -3.195 | 141 | 77/64 |
| 2016–2016 | 1452 | 366 | BAGLAST-SYM730 | 55.256 | 2.189 | -3.195 | 141 | 77/64 |
| 2016–2016 | 1452 | 366 | BAGLAST-RECENT0 | 54.267 | 1.200 | -4.588 | 182 | 93/89 |
| 2016–2016 | 1452 | 366 | BAGLAST-RECENT1 | 55.256 | 2.189 | -3.195 | 141 | 77/64 |
| 2016–2016 | 1452 | 366 | BAGLAST-MIX365730 | 55.256 | 2.189 | -3.195 | 141 | 77/64 |
| 2017–2017 | 1818 | 365 | LAST-NONE | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | LAST-SYM365 | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | LAST-SYM730 | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | LAST-RECENT0 | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | LAST-RECENT1 | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | LAST-MIX365730 | 46.597 | 0.000 | 0.000 | 0 | 0/0 |
| 2017–2017 | 1818 | 365 | BAGLAST-NONE | 49.180 | 2.583 | -3.000 | 151 | 86/65 |
| 2017–2017 | 1818 | 365 | BAGLAST-SYM365 | 50.515 | 3.919 | -1.826 | 146 | 85/61 |
| 2017–2017 | 1818 | 365 | BAGLAST-SYM730 | 49.180 | 2.583 | -3.000 | 151 | 86/65 |
| 2017–2017 | 1818 | 365 | BAGLAST-RECENT0 | 49.180 | 2.583 | -3.000 | 151 | 86/65 |
| 2017–2017 | 1818 | 365 | BAGLAST-RECENT1 | 52.281 | 5.684 | -0.767 | 163 | 95/68 |
| 2017–2017 | 1818 | 365 | BAGLAST-MIX365730 | 49.855 | 3.259 | -2.376 | 153 | 88/65 |
| 2018–2018 | 2183 | 365 | LAST-NONE | 55.632 | 0.000 | 0.000 | 0 | 0/0 |
| 2018–2018 | 2183 | 365 | LAST-SYM365 | 44.368 | -11.263 | -17.301 | 365 | 162/203 |
| 2018–2018 | 2183 | 365 | LAST-SYM730 | 44.368 | -11.263 | -17.301 | 365 | 162/203 |
| 2018–2018 | 2183 | 365 | LAST-RECENT0 | 55.632 | 0.000 | 0.000 | 0 | 0/0 |
| 2018–2018 | 2183 | 365 | LAST-RECENT1 | 44.368 | -11.263 | -17.301 | 365 | 162/203 |
| 2018–2018 | 2183 | 365 | LAST-MIX365730 | 55.632 | 0.000 | 0.000 | 0 | 0/0 |
| 2018–2018 | 2183 | 365 | BAGLAST-NONE | 50.620 | -5.011 | -8.803 | 113 | 48/65 |
| 2018–2018 | 2183 | 365 | BAGLAST-SYM365 | 49.281 | -6.351 | -12.866 | 287 | 132/155 |
| 2018–2018 | 2183 | 365 | BAGLAST-SYM730 | 50.620 | -5.011 | -8.803 | 113 | 48/65 |
| 2018–2018 | 2183 | 365 | BAGLAST-RECENT0 | 52.849 | -2.783 | -7.417 | 172 | 81/91 |
| 2018–2018 | 2183 | 365 | BAGLAST-RECENT1 | 47.052 | -8.580 | -14.672 | 228 | 99/129 |
| 2018–2018 | 2183 | 365 | BAGLAST-MIX365730 | 50.682 | -4.950 | -11.183 | 229 | 105/124 |
| 2019–2019 | 2548 | 365 | LAST-NONE | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | LAST-SYM365 | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | LAST-SYM730 | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | LAST-RECENT0 | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | LAST-RECENT1 | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | LAST-MIX365730 | 51.005 | 0.000 | 0.000 | 0 | 0/0 |
| 2019–2019 | 2548 | 365 | BAGLAST-NONE | 50.506 | -0.499 | -4.698 | 102 | 50/52 |
| 2019–2019 | 2548 | 365 | BAGLAST-SYM365 | 47.516 | -3.489 | -8.727 | 128 | 58/70 |
| 2019–2019 | 2548 | 365 | BAGLAST-SYM730 | 47.883 | -3.122 | -8.691 | 154 | 72/82 |
| 2019–2019 | 2548 | 365 | BAGLAST-RECENT0 | 47.883 | -3.122 | -8.691 | 154 | 72/82 |
| 2019–2019 | 2548 | 365 | BAGLAST-RECENT1 | 47.866 | -3.139 | -8.691 | 152 | 71/81 |
| 2019–2019 | 2548 | 365 | BAGLAST-MIX365730 | 47.883 | -3.122 | -8.691 | 154 | 72/82 |
| 2020–2021 | 2913 | 731 | LAST-NONE | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | LAST-SYM365 | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | LAST-SYM730 | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | LAST-RECENT0 | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | LAST-RECENT1 | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | LAST-MIX365730 | 57.362 | 0.000 | 0.000 | 0 | 0/0 |
| 2020–2021 | 2913 | 731 | BAGLAST-NONE | 53.069 | -4.293 | -7.638 | 227 | 97/130 |
| 2020–2021 | 2913 | 731 | BAGLAST-SYM365 | 51.230 | -6.132 | -10.047 | 309 | 138/171 |
| 2020–2021 | 2913 | 731 | BAGLAST-SYM730 | 51.966 | -5.396 | -9.065 | 317 | 134/183 |
| 2020–2021 | 2913 | 731 | BAGLAST-RECENT0 | 50.830 | -6.532 | -9.998 | 348 | 144/204 |
| 2020–2021 | 2913 | 731 | BAGLAST-RECENT1 | 54.179 | -3.183 | -5.878 | 159 | 64/95 |
| 2020–2021 | 2913 | 731 | BAGLAST-MIX365730 | 48.565 | -8.797 | -13.361 | 429 | 183/246 |

## Interprétation

L'oubli du seul passé de la classe montante (RECENT1) améliore BAGLAST par rapport à son propre témoin sur 2020/21 (54,179 contre 53,069 %), mais reste inférieur au signe LAST (57,362 %). Les trois variantes asymétriques ne produisent aucune décision nouvelle pour LAST sur 2020/21 ; elles ne réparent donc pas son plafond. En 2015, le meilleur résultat BAGLAST-SYM365 atteint 59,098 %, face à un LAST orienté dans le mauvais sens (44,059 %). Cet effet ne se transporte pas en 2018 ou 2020/21 ; en 2018 les demi-vies symétriques et RECENT1 inversent au contraire toutes les décisions de LAST et chutent à 44,368 %. Les scores élevés sur un seul régime ne démontrent pas un signal stable.

Le calcul des écarts aux témoins de chaque alphabet et à SYM365 est dans metrics.json. Les 72 ajustements ne représentent pas 72 grammaires indépendantes. Les données de TEST sont historiques réutilisées, les intervalles sont descriptifs, CUT/TWIN non appariés. Aucune promotion, aucun conseil financier. Reproduction : Node.js, `node runner.js <CSV exact borné>`. Aucune série brute, prédiction individuelle ou poids publié.
