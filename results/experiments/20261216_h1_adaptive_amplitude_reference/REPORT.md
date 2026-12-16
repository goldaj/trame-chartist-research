# H+1 — La référence d’amplitude peut rester simple

Sur 8 760 heures par année, les classifications d’amplitude relative (médiane des 168 heures passées) et fixe (médiane TRAIN) diffèrent sur 1 207 cas en 2020 et 1 131 en 2021, soit 13,78 % et 12,91 %. Les tokens passés restent figés, comme les seuils CUT.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | 53,807 % |
| Côté et sens du mouvement | 56,497 % | 53,846 % |
| + amplitude absolue | 56,188 % | **54,538 %** |
| + amplitude relative | 56,805 % | 54,448 % |
| + relative et version du seuil | 56,173 % | 54,045 % |
| + relative et absolue | 56,288 % | 54,370 % |

En 2021, l’amplitude absolue gagne +0,730 point sur CUT, mais l’intervalle par mois [−0,240 ; +1,617] contient zéro. La relative fait presque jeu égal avec CUT en 2020, sans amélioration du Brier, puis +0,641 point en 2021, également incertain. Les deux versions à budget double ne battent pas la relative sur les deux lots. La règle de conservation des symboles a du sens, mais cette normalisation adaptative ne livre pas de gain directionnel répété.

Contrôle de mutation du futur sur les amplitudes et réponses, assertions de binarité et horaires de clôture. Un test local préalable a détecté une substitution de source non appliquée ; seul le calcul corrigé sur les bougies horaires est publié. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). `python check.py parent.py base.py`. Réserve fermée.
