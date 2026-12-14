# GRAM — l'aire ajoute une frontière, pas besoin de garder tout le mot

Le [test précédent](../20261214_gram_signed_area_collision_depth/REPORT.md) ne trouvait pas d'apport du signe **une fois le temps d’émission fixé**. Avant émission, c’est différent : sur **50 068 préfixes silencieux** et les quatre suites élémentaires possibles pour chacun (**200 272 comparaisons**), le même pas à venir ferme parfois un préfixe et pas l’autre, malgré un contenu et une durée égaux.

| Information retenue sur le préfixe et même prochain pas | Cellules | Cellules avec collision de frontière | Erreurs minimales sur la grille exhaustive |
|---|---:|---:|---:|
| Histogramme, extrémités, changements d’axe, longueur | 20 912 | 3 856 | 18 912 (9,44 %) |
| Même témoin + magnitude de l’aire | 30 192 | 1 400 | 5 952 (2,97 %) |
| Même témoin + aire signée | 35 984 | 0 | 0 |
| État frugal (longueur, x, y, aire signée) | 3 224 | 0 | 0 |

Contre-exemple concret : **X X Y X** et **X Y X X** ont trois pas X et un Y, mêmes extrémités et deux changements d’axe. L’aire vaut respectivement +1 et −1 ; un prochain Y ajoute +3 et ne ferme que le premier mot (4 contre 2). L’état frugal se justifie directement : pour un pas (dx,dy), le terme ajouté est x·dy−y·dx. L’ordre ne doit pas être conservé entièrement pour reproduire exactement la frontière, mais la magnitude seule oublie trop.

Cette distinction est **grammaticale**, pas une prévision de l’événement suivant ni de BTC. La grille de quatre pas est uniformément énumérée, et n’est pas une pondération de marché. Avant un éventuel pilote, fixer un signal inter-flux à horloges attestées, tester la cadence de ces frontières à contenu égal et comparer aux simples nombres d’événements. `python signed_area_boundary_state.py` reproduit le test, sans données réservées ni score directionnel.
