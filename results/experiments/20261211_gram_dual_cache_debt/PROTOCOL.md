# GRAM · double dette de cache

Geler 11 décembre 06:33 UTC. Quatre lettres, cache de deux états initialement vide, pas de préchargement. Comparer les échecs cumulatifs de FIFO, LRU et du cache optimal sur le préfixe déjà entièrement observé au moment de la décision. Fermer au premier préfixe où FIFO et LRU sont tous deux strictement au-dessus de l’optimum, ce qui ignore les écarts d’une seule discipline. Pour le scoring futur, aucune lecture après le préfixe, même pendant le calcul du cache optimum ; ne jamais recoder une coupe passée.

Vérifier sur 4^8 mots le minimum exact par DP sur états et une solution indépendante qui évince la prochaine réutilisation la plus lointaine dans ce seul préfixe. Contrôles : mêmes marges, mêmes nombres finaux de défauts FIFO/LRU, mots inversés, longueur seule et optimum sans dette conjointe. Aucun prix, aucun fit et aucun score BTC.
