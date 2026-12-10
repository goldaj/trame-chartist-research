# GRAM · LATTICEGATE tient dans 22 états
Sur l’alphabet des 25 couples de rangs entre −2 et 2, les aires absolues possibles sont 0, 1, 2, 3, 4, 5, 6 et 8. Il suffit de vérifier que les vecteurs engendrent deux directions distinctes modulo 2, 3 et 5. Chaque test ne garde qu’une droite, l’état vide ou l’état plein. Chacun de ces trois nombres premiers est nécessaire : une paire d’aire exactement 2, 3 ou 5 suffit à montrer que l’omettre donne une fermeture fausse.

Le produit des trois petits automates n’atteint que **26 états** ; le quotient minimal en contient **22**, dont la fermeture absorbante. Cela tient dans cinq bits pour la seule frontière, indépendamment de la longueur du préfixe. L’âge et les descripteurs du mot restent séparés. L’automate et le calcul par PGCD donnent exactement les mêmes premières clôtures sur 16 649 mots, sans aucun prix. Ces 22 états ne s’appliquent pas à d’autres alphabets sans nouvelle vérification.

Rejouer : `PYTHONPATH=. python research/trame_parallel/gram_lattice_automaton.py`. Deux répétitions identiques. [Grammaire d’origine](../20261210_gram_latticegate/REPORT.md).
