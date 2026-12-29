# Atteignabilité du vote de signes pondéré par le rang

Préenregistré avant calcul ; 72 évaluations dont 36/36 témoins identiques sur tous leurs champs précédents, deux replays identiques et 117 contrôles de préfixe. 1 024 fixtures (quatre motifs de rangs ×256 mots), 546 ambigus, 478 forcés, 274 différences réel/réversé. Pour chacun des quatre motifs, les neuf comptes n ont des extrema vérifiés par énumération des sous-ensembles.

## Identité

Soient n positions positives, poids non négatifs w1…w8 ordonnés. La plus petite somme positive est la somme des n plus petits poids : remplacer un poids choisi plus grand par un non choisi plus petit ne l'augmente pas ; itérer jusqu'à atteindre ces n poids. Symétriquement maximum = n plus grands. Le vote signe(2 somme positive − somme totale) est monotone en cette somme. Avec rangs distincts 1…8, total36, n≤2 donne au plus8+7=15<18, n≥6 au moins1+…+6=21>18. Une réversion des poids temporels ne change pas le multiensemble ni n : lorsque les signes extrêmes sont égaux, les deux votes doivent coïncider exactement, même en cas d'égalité de volumes. Ce n'est pas une preuve sur la cible future.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne récente vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 46,597 | 55,632 | 48,995 | 57,362 | 0,000 |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | -7,871 |
| VOTE | 47,779 | 50,266 | 54,479 | 45,908 | 52,252 | 47,951 | -13,785 |
| REVERSED | 44,571 | 49,222 | 56,814 | 49,766 | 51,337 | 50,363 | -11,938 |
| JOINT-COUNT | 54,876 | 54,469 | 48,842 | 50,035 | 51,321 | 53,341 | -7,557 |
| JOINT-REVERSED | 53,148 | 54,570 | 49,609 | 51,553 | 50,820 | 53,556 | -7,727 |
| AMBIG-VOTE | 48,029 | 53,434 | 52,053 | 46,635 | 52,003 | 49,061 | -12,888 |
| AMBIG-JOINT | 54,876 | 54,469 | 48,842 | 50,035 | 51,321 | 53,341 | -7,557 |
| AMBIG-REV | 53,148 | 54,570 | 49,609 | 51,553 | 50,820 | 53,556 | -7,727 |
| AMBIG-MASK | 52,312 | 54,478 | 47,335 | 48,323 | 53,596 | 51,509 | -9,301 |
| COUNT-MASK | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | -7,871 |
| BOUND-MASK | 52,146 | 53,608 | 46,413 | 47,965 | 52,778 | 50,122 | -11,935 |

La couverture ambiguë varie de 203/365 à 293/365, puis553/731 ; nombre de différences de vote réel/réversé hors masque = zéro dans les six fenêtres, conformément à l'identité. AMBIG-JOINT et AMBIG-REV reproduisent exactement les décisions JOINT correspondantes, COUNT-MASK exactement COUNT8. Sur 2020/21, AMBIG-VOTE 49,061 % (170R223D) sous LAST57,362 (borne −12,888 pp), malgré amélioration descriptive vs VOTE47,951. AMBIG-MASK 51,509 et BOUND-MASK 50,122. 2019 AMBIG-MASK53,596 contre LAST48,995, mais borne −2,678 et négative vs les autres témoins. Aucun nouveau candidat strictement positif contre tous, pas de transport. Les extrema atteignables expliquent une partie de la redondance structurelle ; même une ambiguïté large ne garantit pas de classer les directions. TWIN gelé non apparié, réserve fermée.

[Code](run.js) · [Métriques](metrics.json) · [Protocole](PROTOCOL.md). Aucun prix, poids ajusté, décision par origine ni ordre publié.
