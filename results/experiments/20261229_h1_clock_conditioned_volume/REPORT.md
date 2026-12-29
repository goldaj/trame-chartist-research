# Volume relatif à l'heure UTC : aucune amélioration de direction H1

Protocole avant score `937a9a9bf748b95d7914848d93b56661c543198f`. 16/16 SHA, 201 fixtures (bordures de quartiles et décomposition du code) ; les quantiles sont appris sur TRAIN strictement antérieur au TEST, chaque heure possède ≥170 origines d'apprentissage. Deux replays 2,877 et 2,802 s identiques SHA-256 `8a32e5cdaef5dfe599499e1433c233c17402dbbe42d3444daead8548cb302d32`. 24 scores (4/4 BA des deux témoins parent reproduites exactement, 20 nouveaux). Aucun contrôle de délai de première réception ; la causalité du calcul ne prouve pas l'absence de délai de publication.

## 2019AugSep (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs RAW | vs CLOCK | vs LAG | vs phase |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| COUNT | 55.268 | 4/0 | 0.078 | 0.078 | 0.078 | 0.078 | 0.078 |
| CLOCK | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| RAW | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL-LAG | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CLOCK-RAW | 54.654 | 11/15 | -0.839 | -0.839 | -0.839 | -0.621 | -0.839 |
| CLOCK-LOCAL | 53.549 | 65/78 | -2.695 | -2.695 | -2.695 | -2.418 | -2.695 |
| CLOCK-LAG | 54.388 | 11/20 | -1.160 | -1.160 | -1.160 | 0.000 | -1.160 |
| CLOCK-RAW-LAG | 54.460 | 11/19 | -1.190 | -1.190 | -1.190 | -0.371 | -1.190 |
| RAW-LAG | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL-EQUAL | 54.954 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Le quartile local diffère du global sur 163 origines, du quartile retardé sur 565, du décalage d'heure sur 231.

## 2019NovDec (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs RAW | vs CLOCK | vs LAG | vs phase |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| COUNT | 57.022 | 1/1 | -0.149 | -0.149 | -0.149 | -0.149 | -0.149 |
| CLOCK | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| RAW | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL-LAG | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| CLOCK-RAW | 57.088 | 11/10 | -0.392 | -0.392 | -0.392 | -0.457 | -0.392 |
| CLOCK-LOCAL | 55.711 | 70/85 | -2.629 | -2.629 | -2.629 | -2.443 | -2.629 |
| CLOCK-LAG | 56.682 | 12/17 | -0.911 | -0.911 | -0.911 | 0.000 | -0.911 |
| CLOCK-RAW-LAG | 56.829 | 12/15 | -0.716 | -0.716 | -0.716 | -0.226 | -0.716 |
| RAW-LAG | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LOCAL-EQUAL | 57.019 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Le quartile local diffère du global sur 99 origines, du quartile retardé sur 397, du décalage d'heure sur 142.

Malgré une différence réelle d'alphabet, CLOCK, RAW, LOCAL, LOCAL-LAG, RAW-LAG et LOCAL-EQUAL ne changent aucune décision par rapport à LAST, dans les deux fenêtres. La composition secteur horaire × quartile LOCAL déclenche 143 et 155 changements, mais seulement 65 et 70 réparations contre 78 et 85 dommages, BA 53,549 % et 55,711 %, bornes −2,695 et −2,629 pp. CLOCK-RAW récent 57,088 % contre LAST 57,019 %, borne −0,392 : pas de transport. Le contrôle de phase est de même taille que LOCAL sans secteur, pas de témoin de phase de même cardinalité pour CLOCK-LOCAL ; ne pas attribuer une différence d'interaction à la seule heure. CLOCK-LAG est bien apparié en cardinalité. Le raffinement contextualisé n'est pas une nouvelle information directionnelle fiable. Plus haut score du lot 57,088 %, aucun 60 %. Aucun nouveau réglage, réserve fermée, CUT non apparié descriptif.

Rejouer `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`. Agrégats uniquement.
