# GRAM · La distance parcourue ajoute du contenu à front fixé

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Sur 6 694 fermetures, la distance parcourue apporte une information supplémentaire dans **26 des 102 groupes** où temps de saut, front, sens du saut et de clôture, largeur, déplacement net et nombre de demi-tours sont tous identiques. Ces groupes représentent 386 chemins (5,77 % des fermetures). Pour les 4 566 fermetures sans demi-tour, l’efficacité vaut mécaniquement 1.

Par exemple après le saut de `+3` : `−1,+1,−2` et `−3,+2,−1` ferment au même front, tous deux avec deux demi-tours, variation nette −2 et dernière lettre négative. Le trajet total est 4 contre 6, donc efficacité **1/2 contre 1/3**. Le précédent candidat de signe était un alias, ce ratio ne l’est pas. Les miroirs conservent la distance. Pour le transfert, garder le signe terminal comme témoin aux mêmes fronts et tester si l’intensité non signée aide à départager les cas, sans tirer de conclusion d’une présence synthétique plutôt rare. Aucun marché, fit ni réserve. Rejeu `node check.js`.