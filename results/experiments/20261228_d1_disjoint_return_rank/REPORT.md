# Rang ordinal des quatre rendements disjoints · J+1

[Protocole préenregistré](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Commit de gel](https://github.com/goldaj/trame-chartist-research/commit/060d93ba46f71f2ad1fbe0c86fcf922f27b3cf5d)

Contrôle technique : 1 250 fixtures, dont 1 000 orientations de rang dernier/premier distinctes et 610 avec égalité contre le dernier bloc (réplication des deux valeurs de L incluse). Invariance à l'échelle, inversion d'ordre et alphabet vérifiés. Les comparaisons portent sur des rendements de deux jours disjoints, pas quatre observations indépendantes. Les 54 évaluations utilisent exclusivement BTC/USD Bitstamp 2012–21, sans modification de seuil ni réserve. Aucun symbole DEV hors support TRAIN dans les neuf bras. 

| DEV | TRAIN | N | LAST | COUNT-LAST | SIGNED-RANK | ABS-RANK | FIRST-RANK | NEAR | FAR | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1087 | 365 | 44,059 | 51,020 | 49,509 | 45,721 | 51,340 | 45,638 | 49,731 | 54,246 |
| 2016 | 1452 | 366 | 53,068 | 48,031 | 46,282 | 51,364 | 51,703 | 46,731 | 52,793 | 51,117 |
| 2017 | 1818 | 365 | 46,597 | 53,358 | 50,886 | 48,625 | 49,334 | 46,597 | 48,948 | 52,499 |
| 2018 | 2183 | 365 | 55,632 | 51,473 | 52,990 | 49,354 | 56,163 | 51,329 | 54,288 | 51,204 |
| 2019 | 2548 | 365 | 51,005 | 54,978 | 50,909 | 48,198 | 55,393 | 51,005 | 53,781 | 54,264 |
| 2020–21 | 2913 | 731 | 57,362 | 50,216 | 51,071 | 53,804 | 53,384 | 57,362 | 51,555 | 51,769 |

BA en %. 2015 : JOINT 54,246 contre LAST 44,059, borne descriptive +3,856 pp, mais bornes -3,939/-2,672 pp contre COUNT-LAST/FIRST-RANK. 2020/21 : joint 51,769, signed 51,071, absolute 53,804. NEAR = EXACT LAST (0 changement) malgré alphabet élargi ; JOINT 173 réparations, 206 dégradations, borne −10,856 pp vs LAST. Les 98 codes nominaux JOINT n'utilisent que 29 en TRAIN ; les égalités rares et la masse nominale de lissage doivent être distinguées de la taille effective du vocabulaire. Le NLL est descriptif sur probabilités à classes équilibrées, non preuve de calibration sur fréquence brute.

**Conclusion : aucun transport** ; la richesse ordinale change des décisions mais ne bat pas le témoin simple, et le témoin temporel renversé est souvent meilleur. Le point 2015 ne justifie pas un nouveau réglage. TWIN/CUT exacts non appariables ; témoin local uniquement. Aucune promotion ni conclusion financière. Réserve fermée.
