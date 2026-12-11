# GRAM — même déplacement total mais attente maximale différente

764 clôtures sur 3 125 mots (24,45 %) : 150 à longueur 3, 310 à 4, 304 à 5. À cinq symboles, 1 829 mots débordent le parking ; un motif déjà scellé n'est pas récrit si le suffixe déborde. Tous les préfixes comparables occupent exactement les mêmes places et ont la même somme de retards dans les deux sens. Aucun mot constant ne ferme.

`[1,0,0,0,0]` ferme à trois : somme 2 dans les deux sens, maximum 2 contre 1. `[0,1,0,0,0]` conserve l'inventaire mais ne ferme pas. Une expérience éventuelle doit conserver le témoin d'arrêt pour débordement et un témoin quantité/durée. Pas de test BTC. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_parking_max_delay.js) · [Mesures](metrics.json).
