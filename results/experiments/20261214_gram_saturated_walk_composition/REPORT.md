# GRAM — un token de bloc exact peut préserver l'état, pas la minute de coupure

Pour un bloc de pas minute et une marche écrêtée, trois valeurs suffisent : somme des pas, image du bord inférieur et image du bord supérieur. Si le résumé est (S,L,U), le bloc applique `clip(x+S,L,U)` pour tout état initial admissible. En ajoutant un pas a, l'identité de double écrêtement donne `clip(clip(x+S,L,U)+a,0,K)=clip(x+S+a,clip(L+a,0,K),clip(U+a,0,K))`. La composition de blocs additionne donc les sommes et fait passer les deux images dans le bloc suivant. La représentation ne nécessite pas de connaître l'état initial. Elle demande les pas minute comme entrée, pas un OHLC M5 agrégé.

Vérification exhaustive : 6 561 mots, 32 805 vérifications d'état et 59 049 coupes, aucune divergence. En revanche **54 des 149 groupes** de même résumé et histogramme ont plusieurs dates exactes de fusion. Même exemple simple : sept baisses et un neutre, selon la position du neutre le premier reset arrive au pas 4 ou 5. Donc on peut agréger M1→M5 exactement pour **l'état aux frontières de bloc**, pas pour dater un événement interne. Pour cette seconde question garder des préfixes ou une horloge d'intervalle, pas l'heure de clôture comme heure de l'événement. Aucun score ni donnée de marché.

Reproduction : `python gram_saturated_walk_composition.py`.
