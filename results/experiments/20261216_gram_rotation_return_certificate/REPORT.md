# GRAM — Un certificat exact pour savoir si la rotation peut être un témoin

Pour tous les départs j, le creux d’une rotation est le minimum des préfixes doubles aux indices j+1 à j+n, moins le préfixe au départ j. Une file monotone calcule toutes les réponses en O(n) au lieu de O(n²). Le code égale exactement l’énumération sur 41 400 paires (chemin, distance) synthétiques, alphabets ±1 et ternaire, longueurs 1 à 8, distances 1 à 4.

| Statut | Binaire | Ternaire |
|---|---:|---:|
| Retour certain dès le point final | 498 | 8 426 |
| Aucune rotation ne revient | 758 | 18 876 |
| Certaines rotations mais pas toutes | 784 | 12 058 |

**Il ne peut pas y avoir retour pour toutes les rotations si le point final reste au-dessus de l’ancre.** Choisir le départ dont le préfixe est minimal parmi 0 à n−1. Avant le bouclage, les préfixes relatifs sont non négatifs sauf éventuellement au point n, qui est au moins égal au déplacement final (le minimum de départ est ≤0) ; après le bouclage ils sont tous au moins égaux au déplacement final. Si ce dernier ne touche pas l’ancrage, ce départ ne le touche pas non plus.

Ce certificat éclaire le [faible nombre de recodages J+1](../20261216_d1_overnight_excursion_carry/REPORT.md), sans prétendre distinguer absence de signal et témoin peu discriminant sur marché. Publier la part des rotations capables de changer le statut, et choisir la distribution du témoin avant d’observer la direction cible. Rejeu : `python check.py`.
