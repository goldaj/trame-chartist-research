# GRAM — 1 440 tokens peuvent ne représenter que 60 nouvelles observations

La performance vraie est 50 % dans chaque simulation. On applique un intervalle dit « à 95 % » aux 1 440 tokens, ou aux 60 éditions indépendantes dont ils proviennent, sur 2 000 panels par scénario.

| Dépendance des tokens par édition | Couverture naïve | Couverture par édition |
|---|---:|---:|
| Un résultat répété 24 fois | 29,2 % | 94,4 % |
| Une édition sur deux partagée en moyenne | 42,4 % | 94,9 % |
| Tokens indépendants | 95,1 % | 95,3 % |

Quand le résultat est copié, la largeur moyenne de l’intervalle passe de 5,1 à 25,8 points en comptant correctement les éditions. Ce test n'est pas une loi sur la dépendance réelle des rendements : l’une des hypothèses extrêmes est construite. Pour un champ macro répété à chaque heure, publier la fréquence des éditions et les clusters pertinents, pas seulement la quantité de tokens ; mesurer sur BTC par blocs plutôt que déduire une taille d’échantillon à partir du cas fictif. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
