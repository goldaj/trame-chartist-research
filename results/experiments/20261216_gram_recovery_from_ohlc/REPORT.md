# GRAM — Deux bougies courtes récupèrent beaucoup plus de frontières que l’ordre des extrêmes

| Observation du chemin | Signatures | Chemins à première coupe ambiguë | Dont existence même ambiguë | Coupe certaine et datée |
|---|---:|---:|---:|---:|
| Un seul OHLC | 95 | 5 101 | 4 528 | 7 |
| OHLC + ordre des premières atteintes des extrêmes | 109 | 5 015 | 4 350 | 13 |
| Deux OHLC de quatre pas | 484 | 833 | 160 | 284 |

Les chemins sont les 6 561 trajectoires entières à pas −1/0/+1. Le nombre de signatures ambiguës peut augmenter quand on affine la mesure puisqu’on scinde des groupes; le meilleur indicateur ici est le nombre de **chemins dont la coupe n’est pas identifiée**, de 5 101 à 833. L’ordre haut/bas n’en résout que 86, contre 4 268 grâce aux bougies plus fines. Une coupe non identifiée peut être impossible dans certains ordres et certaine dans d’autres. Fixer seulement les bornes du futur instant ne remplace pas un ensemble de dates admissibles : trois signatures du format deux bougies ont des dates possibles non contiguës.

Les 59 049 tests de préfixe garantissent que la frontière du chemin complet déjà vu ne change pas si l'on ajoute des pas. Ils ne permettent **pas** de dater une frontière avant l’arrivée de la bougie utilisée pour la déduire. Relation structurelle pour la [grammaire de recul–restitution](../20261216_d1_mutual_drawdown_boundaries/REPORT.md), aucune donnée marché. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Scores](results.json).
