# H1 · Le dictionnaire de veille ne dépasse pas CUT après contrôle d’émission

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **43 800 origines** appariées, **43 773** exemples TRAIN. Le tampon ne livre que sa taille courante ; chaque mot est daté à l’émission effective, et toutes les variantes utilisent un instantané à (o−1h). Les frontières à minuit, l’empreinte CUT et bougies, la mutation du futur et l’identité des labels H+1 ont été contrôlées. Long et court diffèrent sur 41 399 origines dans les champs, donc le témoin court n’est pas inerte.

| Bras | Précision équilibrée | Brier | Réparées / ajoutées | IC 95 % écart contre CUT |
|---|---:|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — | — |
| Dictionnaire jusqu’à 6 lettres | 55,714 % | 0,245646 | 480 / 476 | −0,139 à +0,144 pt |
| Dictionnaire jusqu’à 2 lettres | 55,754 % | 0,245638 | 216 / 197 | −0,045 à +0,126 pt |
| Frontières fixes par 3 lettres | 55,720 % | 0,245622 | 162 / 160 | −0,075 à +0,083 pt |

Le dictionnaire long déclenche 956 changements, sans bénéfice équilibré : les deux classes directionnelles ne pèsent pas comme leur effectif brut. Le court a +0,040 point brut sans gain établi ; le découpage fixe est meilleur en Brier descriptif. Le test n’étaye pas l’apport de mots longs à H+1. Aucun score n’est promu, aucun cas ou prix publié, réserve fermée.
