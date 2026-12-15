# GRAM · Une règle de répétition permet de couper plus tôt si elle est vraie
Sur 15 625 trajectoires synthétiques de six pas, empêcher certaines répétitions restreint les suites possibles. On peut alors déterminer plus tôt le signe de leur somme. Les résultats se dégradent quand la contrainte n'est pas respectée **après** l'émission.

| Règle | Mots légaux | Coupes avant le 6e pas | Témoin sans contrainte, mêmes mots | Avance stricte vs témoin | Erreurs parmi les coupes hors modèle |
|---|---:|---:|---:|---:|---:|
| Même symbole non nul interdit deux fois de suite | 6 765 | 2 298 (33,97 %) | 2 178 (32,20 %) | 526 | 30/642 (4,67 %) |
| Même signe non nul interdit deux fois de suite | 2 753 | 780 (28,33 %) | 492 (17,87 %) | 516 | 170/640 (26,56 %) |

Exemple : après `[2,0,2,0]`, il reste deux pas et la somme vaut +4. Sans contrainte, deux −2 peuvent encore l'annuler ; si le même signe non nul ne peut pas se répéter, la somme finale reste strictement positive. Le premier cas est confirmé un pas plus tard. Sur tous les mots respectant la syntaxe choisie, aucune coupe précoce n'indique un mauvais signe. Les supports légaux diffèrent : pour attribuer un gain à la syntaxe, comparer chaque ligne à son propre témoin, pas les deux taux bruts entre eux.

Le code confronte la programmation dynamique à l'énumération des suffixes et vérifie que modifier le suffixe ne change jamais une émission passée. On n'annule pas après coup une émission devenue fausse. Conclusion : c'est un **certificat conditionnel** sur un mot synthétique, pas une preuve de prévisibilité du BTC. Pour le promouvoir, mesurer la fréquence réelle des violations après chaque coupe, définir un repli et comparer aux coupes de même durée sur le même support avant d'entraîner quoi que ce soit. Aucun prix ni réserve.

Rejeu `python check.py`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).