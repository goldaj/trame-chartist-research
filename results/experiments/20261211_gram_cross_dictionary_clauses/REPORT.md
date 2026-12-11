# GRAM — Transfert asymétrique de deux dictionnaires locaux

Deux relectures identiques. **16 524 clôtures sur 59 049 motifs (27,98 %)** : 4 752 à longueur 8, 11 772 à 10, aucune à 6. Échanger les moitiés d’un préfixe fermé échange les deux coûts ; ajouter un futur constant ne change aucune des clôtures testées.

`00010|10021` et `00010|10201` ont les mêmes histogrammes dans chaque moitié, des extrémités identiques et un plus long facteur partagé de longueur 2. Les nombres de phrases nécessaires pour reconstruire gauche/droite s’inversent pourtant : **3/4 puis 4/3**. Le coût mesure donc aussi la réutilisation de fragments, pas seulement la quantité de motifs partagés. À tester sur BTC contre histogrammes, durée et longueur du facteur partagé ; pas encore de score prédictif.

Reproduction : `node research/trame_parallel/gram_cross_dictionary_clauses.js`.
