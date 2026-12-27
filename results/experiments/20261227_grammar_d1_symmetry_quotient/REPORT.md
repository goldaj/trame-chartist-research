# Grammaires quotient par inversion et retournement J+1

Protocole préalable [18b4f9d](https://github.com/goldaj/trame-chartist-research/commit/18b4f9d16e300701fd20606bc7d4cd9062caa11f). 54 ajustements, 2 alphabets 256 mots + LAST, six fenêtres de support commun 34 jours. Fixtures : involutions sur 256 mots de chaque alphabet, commutation, normalisation et équivariance des distributions : PASS. Deux calculs identiques. La symétrie formelle des signes n'est pas une hypothèse économique garantie, notamment en présence des égalités classées non-hausses. 

| Fenêtre | Bras | BA % | Borne basse Δ LAST pp | Borne basse Δ FREE pp | Changements vs LAST |
|---|---|---:|---:|---:|---:|
| 2015–2015 | LAST | 44.059 | 0.000 | 0.000 | 0 |
| 2015–2015 | SIGN-FREE | 47.247 | -3.767 | 0.000 | 170 |
| 2015–2015 | SIGN-FLIP | 51.255 | 1.082 | -0.048 | 182 |
| 2015–2015 | SIGN-REVERSE | 49.824 | 1.969 | -2.030 | 168 |
| 2015–2015 | SIGN-BOTH | 51.304 | 1.666 | -2.411 | 180 |
| 2015–2015 | MAG-FREE | 47.049 | -2.678 | 0.000 | 178 |
| 2015–2015 | MAG-FLIP | 46.069 | -4.240 | -5.439 | 175 |
| 2015–2015 | MAG-REVERSE | 50.888 | 1.630 | -1.073 | 182 |
| 2015–2015 | MAG-BOTH | 48.678 | -1.256 | -3.182 | 166 |
| 2016–2016 | LAST | 46.932 | 0.000 | 0.000 | 0 |
| 2016–2016 | SIGN-FREE | 55.183 | 2.584 | 0.000 | 162 |
| 2016–2016 | SIGN-FLIP | 56.859 | 3.078 | -3.365 | 176 |
| 2016–2016 | SIGN-REVERSE | 56.905 | 4.015 | -2.578 | 164 |
| 2016–2016 | SIGN-BOTH | 53.819 | 1.309 | -5.660 | 146 |
| 2016–2016 | MAG-FREE | 53.104 | 0.915 | 0.000 | 175 |
| 2016–2016 | MAG-FLIP | 52.225 | -0.320 | -4.033 | 174 |
| 2016–2016 | MAG-REVERSE | 50.907 | -1.342 | -5.385 | 174 |
| 2016–2016 | MAG-BOTH | 49.212 | -1.917 | -6.982 | 169 |
| 2017–2017 | LAST | 46.597 | 0.000 | 0.000 | 0 |
| 2017–2017 | SIGN-FREE | 52.159 | 0.243 | 0.000 | 187 |
| 2017–2017 | SIGN-FLIP | 52.835 | 0.667 | -3.273 | 179 |
| 2017–2017 | SIGN-REVERSE | 49.625 | -2.983 | -6.989 | 190 |
| 2017–2017 | SIGN-BOTH | 52.804 | 0.755 | -3.538 | 199 |
| 2017–2017 | MAG-FREE | 53.585 | 2.259 | 0.000 | 172 |
| 2017–2017 | MAG-FLIP | 52.802 | 2.445 | -4.651 | 194 |
| 2017–2017 | MAG-REVERSE | 51.421 | -1.219 | -5.465 | 203 |
| 2017–2017 | MAG-BOTH | 52.542 | 1.531 | -5.479 | 224 |
| 2018–2018 | LAST | 44.368 | 0.000 | 0.000 | 0 |
| 2018–2018 | SIGN-FREE | 51.969 | 2.279 | 0.000 | 194 |
| 2018–2018 | SIGN-FLIP | 48.432 | -0.653 | -7.695 | 201 |
| 2018–2018 | SIGN-REVERSE | 47.388 | -1.388 | -8.490 | 167 |
| 2018–2018 | SIGN-BOTH | 47.884 | -1.105 | -7.978 | 177 |
| 2018–2018 | MAG-FREE | 50.740 | 0.752 | 0.000 | 169 |
| 2018–2018 | MAG-FLIP | 52.301 | 2.918 | -1.560 | 173 |
| 2018–2018 | MAG-REVERSE | 52.127 | 2.697 | -1.356 | 162 |
| 2018–2018 | MAG-BOTH | 47.057 | -2.632 | -8.468 | 162 |
| 2019–2019 | LAST | 51.005 | 0.000 | 0.000 | 0 |
| 2019–2019 | SIGN-FREE | 55.576 | -2.541 | 0.000 | 169 |
| 2019–2019 | SIGN-FLIP | 55.127 | -2.882 | -3.549 | 181 |
| 2019–2019 | SIGN-REVERSE | 52.069 | -5.002 | -8.096 | 182 |
| 2019–2019 | SIGN-BOTH | 55.442 | -3.066 | -5.529 | 198 |
| 2019–2019 | MAG-FREE | 48.945 | -9.683 | 0.000 | 193 |
| 2019–2019 | MAG-FLIP | 53.166 | -3.656 | 0.241 | 170 |
| 2019–2019 | MAG-REVERSE | 48.329 | -10.578 | -3.649 | 210 |
| 2019–2019 | MAG-BOTH | 48.661 | -8.052 | -5.699 | 187 |
| 2020–2021 | LAST | 57.362 | 0.000 | 0.000 | 0 |
| 2020–2021 | SIGN-FREE | 49.355 | -12.127 | 0.000 | 365 |
| 2020–2021 | SIGN-FLIP | 50.532 | -11.130 | -1.077 | 381 |
| 2020–2021 | SIGN-REVERSE | 49.202 | -11.911 | -2.799 | 375 |
| 2020–2021 | SIGN-BOTH | 49.995 | -11.924 | -2.340 | 386 |
| 2020–2021 | MAG-FREE | 52.759 | -9.211 | 0.000 | 370 |
| 2020–2021 | MAG-FLIP | 50.149 | -11.138 | -4.994 | 382 |
| 2020–2021 | MAG-REVERSE | 53.489 | -7.876 | -1.655 | 438 |
| 2020–2021 | MAG-BOTH | 51.816 | -9.654 | -4.483 | 414 |

2020/21 : LAST57,362 %, SIGN-FREE49,355, SIGN-FLIP50,532, MAG-FREE52,759, MAG-REVERSE53,489 (meilleur parmi les grammaires, borne Δ LAST −7,876) ; la contrainte d'inversion ne stabilise pas le signal. MAG-FLIP 2019 gagne contre son propre faible FREE (53,166 contre48,945, borne+0,241), mais pas contre LAST51,005 (borne−3,656), et se dégrade en 2020/21. La contrainte peut réduire variance en théorie, mais on n'observe pas de gain directionnel transporté. Le NLL sous prior équilibré est fourni dans metrics.json, pas une calibration réelle du marché. Les variantes d'ordre et inversion ne doivent pas être considérées comme des sources indépendantes. Pas de retune, TWIN non apparié, réserve fermée, aucune promotion. 

Reproduction `node runner.js <CSV borné>`. Aucune série brute, poids ni décisions unitaires publiés.
