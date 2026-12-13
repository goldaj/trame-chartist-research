# GRAM · Une balise peut resynchroniser le futur tout en perturbant le présent

[Protocole avant test](PROTOCOL.md) · [Code](check.py). **6 561 mots**, six positions remappées par mot, 2 529 mots avec une balise `22` authentique dans le suffixe. Les journaux de préfixe sont invariants à l’ajout du futur. Les écarts d'emplacement et avec cause coïncident ici.

| Parseur | Frontières par suffixe original → inséré | Écart sans balise (24 192 positions) | Écart avant balise (6 867) | Écart dès la vraie balise (8 307) |
|---|---:|---:|---:|---:|
| Cadence 4 | 2,000 → 2,000 | 66,67 % | 68,81 % | 64,90 % |
| Suffixe fixe | 0,667 → 0,556 | 2,03 % | 3,45 % | 0 % |
| Adaptatif | 0,600 → 0,498 | 2,62 % | 3,87 % | 0,14 % |
| Adaptatif + remise à zéro | 1,271 → 1,398 | **6,40 %** | **14,78 %** | **0 %** |

Avec remise à zéro, les états coïncident exactement à la balise authentique sur 2 529/2 529 mots : même mode, parité remise à zéro, même symbole précédent. Le futur identique produit donc les mêmes frontières. Mais le symbole inséré peut lui-même former une fausse balise avec son voisin ; les écarts totaux passent de 912 à 2 564 sur 39 366 positions. C'est un compromis concret entre propagation après une vraie balise et faux déclenchements avant celle-ci. Les densités diffèrent : ce test n'isole pas un effet à budget égal. Un test suivant devra opposer une balise issue d'une horloge extérieure à une balise trouvée dans le signal, avec témoin de fréquence d'émission apparié. Aucun marché, fit ni score.
