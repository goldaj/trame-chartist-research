# GRAM · collision de réception au bouclage d’un motif

Le calcul par résidus et la répétition explicite concordent sur **391 012 préfixes interrogés**. Sur les **65 536 mots** complets, **855** (1,30 %) ferment : 256/192/256/92/59 aux pas 4–8. Renverser le mot entier change la date ou l’existence du premier arrêt dans 1 696 cas.

`11421111` ferme au pas 4 : les réceptions absolues [1,2,6,5] sont distinctes et le délai moyen vaut 2, mais leur repli [1,2,2,1] donne deux collisions de phase. Le préfixe précédent est valide. `42111111` ne ferme pas avec les mêmes lettres. La règle ne suppose aucune répétition réelle du marché : elle teste seulement si le motif courant supporterait une répétition sans chevauchement.

Pilote à comparer à durée, histogramme, délai moyen entier, collision absolue, repli sans la garde de stock et ordre inversé. Bien séparer la fermeture et la capacité à prévoir la direction BTC. Deux rejeux identiques : `node research/trame_parallel/gram_periodic_landing_collision.js`. Aucun ajustement ni score marché.
