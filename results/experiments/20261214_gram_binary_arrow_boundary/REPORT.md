# GRAM — les trigrammes confondent l'orientation et le bord

Dans un mot binaire, les seuls triples non palindromiques se groupent en 001↔100 et 110↔011. Dans le graphe des paires, 001 part du nœud 00 et 100 y arrive (000 est une boucle). Leur différence est donc exactement « commence par 00 » − « finit par 00 ». Même preuve en 11 pour le second couple. Cette identité tient sur les **40 960** préfixes essayés. Avec début et fin appariés, cette flèche temporelle à trois symboles disparaît.

À quatre symboles, on trouve `000000101100` et `000000110100` : mêmes extrémités de trois bits, mêmes comptes de triples, mais 0010−0100 vaut +1 puis −1. L'effet est donc distinct de cet histogramme et des bords. La règle causale à seuil 2 reste très rare dans le témoin uniforme exhaustif : **41/4 096** mots, seulement trois d'entre eux avec même préfixe et suffixe de trois bits. Le mot renversé ferme aussi dans 34 de ces cas, dont 22 à une autre date. Cela ne mesure pas sa couverture BTC ; contrôler la couverture et les erreurs accessibles **avant** tout fit.

Reproduction : `python gram_binary_arrow_boundary.py`. Pas de prix ni de score.
