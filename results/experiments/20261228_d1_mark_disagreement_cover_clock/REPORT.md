# Couverture des désaccords de marques — découpage J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/df601a157931942c8035fed0bb59afb4c06a59ee/results/experiments/20261228_d1_mark_disagreement_cover_clock/PROTOCOL.md). 54 évaluations, 39 329 fixtures synthétiques (8^5 + 3^8), 865 312 contrôles de préfixe, 2 500 contrôles d'invariance affine. 13 905 premières frontières COUNT précèdent strictement COVER sur ces fixtures abstraites ; ce n'est pas une fréquence de marché. 623 durées exactement reproduites par CLOCK-LAG sur le corpus complet. Un seul débit de temps : clôtures UTC quotidiennes. Prix et marques déjà clôturés, pas de ré-étiquetage.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 53,068 | 46,597 | 44,368 | 51,005 | 57,362 |
| AGE | 49,274 | 46,749 | 54,337 | 45,017 | 52,950 | 53,207 |
| LENGTH | 49,246 | 53,269 | 45,404 | 49,564 | 50,194 | 47,139 |
| EMIT | 51,654 | 52,518 | 51,530 | 50,604 | 51,836 | 50,743 |
| COVER | 52,499 | 55,366 | 46,155 | 49,787 | 51,189 | 52,848 |
| COUNT-CLOCK | 49,910 | 49,075 | 50,392 | 51,605 | 54,063 | 53,204 |
| FIX4 | 51,704 | 48,690 | 48,719 | 53,355 | 54,545 | 50,648 |
| CLOCK-LAG | 55,110 | 49,881 | 47,998 | 52,127 | 51,953 | 49,765 |
| TOKEN-LAG | 54,380 | 55,577 | 47,707 | 54,609 | 50,075 | 50,614 |

BA en %. En 2020/21, COVER clôture 124 fois (80 déclenchements avant/au cap), COUNT 143 (119), FIX4 182, CLOCK-LAG 124 ; les tokens COVER/COUNT divergent sur 389/731 dates et COVER/CLOCK-LAG sur 319. La frontière est donc réellement différente. COVER 52,848 % vs LAST 57,362 %, −25 décisions correctes nettes, borne −7,643 points. Il bat CLOCK-LAG sur ce lot (borne +0,332), mais pas COUNT ni FIX4 de manière établie. En 2015, COVER 52,499 % contre LAST 44,059 %, borne +3,500 mais inférieur à CLOCK-LAG 55,110 %. En 2016, les bornes contre COUNT et FIX4 sont positives (+1,510 et +1,155) mais pas contre LAST ni CLOCK-LAG. Aucun résultat stable sur l'ensemble des comparateurs et périodes. Ne pas retuner.

La proposition mathématique OR=7 ⇒ somme des nombres de bits ≥3 s'applique au même préfixe ; elle n'ordonne pas les frontières successives après des réinitialisations différentes. Les 3 types peuvent être corrélés par les contraintes OHLC. Une qualification éventuelle du support légal ne vaut pas une preuve de performance.

TWIN 56,317% seulement descriptif. Rejouer `node evaluate.js <CSV_borné_2012_2021>`. Agrégats uniquement. Réserve fermée, aucun 60% confirmé.
