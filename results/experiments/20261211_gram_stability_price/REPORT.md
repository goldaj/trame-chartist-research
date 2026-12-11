# GRAM — le coût d'un appariement stable

18 956 fermetures sur 65 536 paires (28,92 %) : 6 144 à longueur 2, 7 072 à 3, 5 740 à 4. Surcoûts 2 (13 052), 4 (5 828) ou 6 (76). Les 256 paires de voix identiques ne ferment jamais, et les suffixes n'affectent aucune première fermeture.

`[2,1,0,0]` contre `[1,0,0,0]` ferme à deux : affectation diagonale de coût 6 mais la paire (seconde position de la première voix, première de la seconde) préfère se lier, et l’optimum stable coûte 8. Permuter les deux premiers symboles de la première voix préserve les inventaires mais supprime toute fermeture. Aucun signal BTC mesuré. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_stability_price.js) · [Mesures](metrics.json).
