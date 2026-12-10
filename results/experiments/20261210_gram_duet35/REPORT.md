# GRAM — le duo de périodes 3 et 5 dépasse-t-il le dernier signe ?

Sur 4 096 mots binaires de douze lettres, la voix `00011` combinée à `011` force un signe dans 1 654 fenêtres (275 préfixes distincts). Le signe est celui de la dernière lettre **473** fois et son inverse **1 181** fois. La voix `00101` de même densité ferme dans 2 413 fenêtres (184 préfixes distincts) ; toutes inversent la dernière lettre.

Pourtant, en groupant les préfixes fermés par **longueur, nombre de uns et suffixe de deux signes**, aucune des 56 cellules groupées ni des 49 espacées ne contient deux prédictions de signe opposées. Le cas groupé est donc plus riche que l'inversion simple, mais ce test ne montre aucun apport au-delà de ces trois informations parmi les clôtures observées. Cela ne dit pas que leurs instants ou leur couverture se réduisent à ces informations, ni que l'équivalence est vraie à longueur arbitraire.

Tests de rotation et de préfixe exacts, deux exécutions identiques ; `node research/trame_parallel/gram_duet35.js`. Aucun prix ou score BTC.
