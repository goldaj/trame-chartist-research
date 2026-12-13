# VALID · Le témoin eulérien J+1 a du choix, mais ne change pas toujours les boucles

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Le comptage entier par arborescences et dernières sorties a reproduit la taille exacte des **1 578 classes** du banc de **6 561 mots**, y compris les boucles et arcs parallèles. Contrôle UTC et empreintes des mêmes bougies Bitstamp et dates cibles réussi.

Sur les **1 826 journées** du [pilote eulérien](../20261213_d1_loop_euler_witness/REPORT.md), en conservant toutes les transitions adjacentes et les deux extrémités :

- **53** journées n'ont qu'un ordre compatible ; **1 773** (97,10 %) ont au moins une alternative.
- Le nombre d'ordres, original inclus, a pour médiane **280** (quartiles 24 et 4 224, 90ᵉ percentile 51 840, maximum 7 560 000).
- Le tirage fixé a effectivement changé **1 687** mots ; il a laissé inchangés **86** mots malgré une alternative possible.
- Le tirage change la signature des boucles sur **1 004 jours** (54,98 %). C'est une borne basse de la capacité à modifier ces champs, les 1 773 jours changeables étant une borne haute. Le cardinal des mots ne prouve pas celui des signatures.

**Décision.** Le test réel précédent n'était pas presque inerte : plus de la moitié des vecteurs changent. Il n'avait cependant pas le pouvoir d'un contrôle uniformément échantillonné parmi toutes les signatures. Si nécessaire, distinguer à l'avance la proportion modifiable et la fréquence obtenue par échantillonnage, sans sélectionner la graine après résultat. Aucun fit ni score nouveau, aucun cas, prix ou accès à la réserve.
