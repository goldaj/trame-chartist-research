# VALID · Le quorum sensible aux chemins ouverts sur BTC

À 75 %, le quorum pour tous les ordres ferme **5 306** fenêtres M1 H+1 et **228** J+1. Sur les seuls ordres sortis, il ferme **8 205** et **365** fenêtres ; la première frontière diffère dans **2 965** et **141** cas. Les sorties totales ambiguës retrouvent exactement le précédent audit (7 557 et 329). La composition vérifie que le nombre total de chemins s’obtient en multipliant par le nombre de permutations distinctes de chaque bloc. Le quorum est une propriété de ce témoin, pas une fréquence attendue du marché.

Rejouer : `PYTHONPATH=. python research/trame_parallel/valid_blockquorum_market.py`. Deux sorties identiques. Aucun fit ou prix publié, aucune réserve.
