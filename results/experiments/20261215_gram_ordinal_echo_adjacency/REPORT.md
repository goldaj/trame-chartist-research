# Écho ordinal : un meilleur départage réduit le biais, mais son inverse aussi

Sur 331 776 cas synthétiques, donner la priorité aux paires adjacentes uniquement entre donneurs à distance totale égale réduit les ex æquo de **25,72 % à 14,02 %**. Le donneur choisi change **21 528 fois (6,49 %)** ; dans tous ces cas, son mot change aussi. Avec le reliquat des égalités départagé au plus récent, la fréquence de ce dernier descend de **43,16 % à 38,38 %**. Les 39 768 matchs exacts sont préservés.

**Le témoin qui favorise les paires non adjacentes donne exactement les mêmes chiffres agrégés.** L’amélioration est une résolution de collisions, pas une preuve en faveur de la proximité dans le temps. Parmi les 46 512 égalités restantes dans chaque raffinement, 19 296 ne contiennent plus que des copies du même mot parmi les minimisateurs ; aucun critère dérivé du mot seul ne peut départager ces donneurs. Un partage égal redonne exactement 1/3 par donneur dans les trois cadres.

Pour un test marché, garder adjacent contre non-adjacent à budget identique et comparer l’agrégation des suites portant le même mot ; ne pas créditer la récence héritée du départage. Aucun score de BTC, aucune réserve. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs`.
