# GRAM · FORMCUBE-STOP : fermer aussi lorsqu’aucune suite n’est possible

Au lieu d’attendre douze lettres pour abandonner une phrase, on émet un token d’échec dès qu’aucune extension admissible ne subsiste. Le symbole suivant ouvre une nouvelle phrase. Une réussite ne bouge pas pour une phrase de même départ ; ce sont les départs suivants qui peuvent changer.

Sur les **531 441** suites équiprobables de longueur douze, la durée moyenne du premier fragment tombe de **11,99 à 5,98 lettres**. 4 392 premiers fragments sont des réussites, et la famille des 16 371 premiers terminaux forme un code préfixe complet (somme de Kraft exactement égale à 1). Les deux débuts AAABBBA et AABBABA ont mêmes comptes et extrémités, mais le premier coupe à trois puis six ; le second reste ouvert. Le flux de fixture vérifie échec à trois, réussite au palier neuf, puis réussite au palier douze, ainsi que l’invariance sous ajout d’un suffixe.

Ce double alphabet augmente le nombre de tokens, pas nécessairement l’information utile. Un pilote devrait comparer simulation continue à fenêtre fixe, publier âge et échec/succès, puis tester si le type du terminal bat la durée seule. Aucun marché, aucun fit, aucun score BTC. Deux relectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/gram_formcube_impossible.py`.
