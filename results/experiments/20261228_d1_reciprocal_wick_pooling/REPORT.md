# Mèche multiplicative et symétrie de numéraire · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json), commit préalable `40aae0bbd6c0ac18e3831f815c18dfc0bebe6d06`. 54 évaluations, 30 BA anciennes reproduites, 24 nouvelles, deux sorties identiques.

525 bougies sur grille positive, transformation exacte 60/p. Le signe multiplicatif haut×bas−U×D s'inverse sous la réciprocité et les deux autres signes aussi. Les 27 codes sont réalisables. Le contraste arithmétique et le multiplicatif divergent sur 65/525 fixtures. Il s'agit d'une propriété de représentation, pas d'une preuve qu'un autre numéraire financier apporte un signal.

| TEST | Origines | Codes de mèche distincts | LAST | WICK | JOINT | MIRROR-WICK | MIRROR-JOINT | LOG-WICK | LOG-JOINT | MIRROR-LOG-WICK | MIRROR-LOG-JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 5 | 44,059 | 46,920 | 47,202 | 43,760 | 43,760 | 46,388 | 46,670 | 43,760 | 44,042 |
| 2016 | 366 | 2 | 53,068 | 46,575 | 46,575 | 46,896 | 51,630 | 48,214 | 48,535 | 46,932 | 50,678 |
| 2017 | 365 | 6 | 46,597 | 46,597 | 47,042 | 52,236 | 52,236 | 49,100 | 48,870 | 52,482 | 52,482 |
| 2018 | 365 | 4 | 44,368 | 47,985 | 47,985 | 50,276 | 50,276 | 48,522 | 48,522 | 50,297 | 50,297 |
| 2019 | 365 | 1 | 51,005 | 51,005 | 51,005 | 44,110 | 44,110 | 48,666 | 48,666 | 44,376 | 44,376 |
| 2020–21 | 731 | 9 | 57,362 | 51,256 | 57,362 | 56,106 | 56,106 | 51,155 | 51,155 | 52,434 | 52,308 |

Sur 2020–21 seulement 9/731 codes changent, mais LOG-JOINT change 236 décisions contre JOINT, et MIRROR-LOG-JOINT 231 contre MIRROR-JOINT : effet du fit (les cellules sont réestimées), pas 236 nouveaux signaux d'origine. LOG-JOINT 51,155 % contre JOINT/LAST57,362 %, borne −9,146 pp, 85 réparations et 151 dommages. MIRROR-LOG-JOINT 52,308 % contre MIRROR-JOINT56,106 %, borne −6,800 pp, contre LAST −8,939 pp. En 2017, MIRROR-LOG-JOINT gagne sur LAST (borne +1,116 pp), mais ne dépasse pas robustement le témoin miroir arithmétique (−0,962 pp), ni sa propre ablation (−1,776 pp). Pas de transport ni de gain incrémental établi pour cette symétrie relative. Aucun ajustement après TEST, réserve fermée, CUT/TWIN non appariés.
