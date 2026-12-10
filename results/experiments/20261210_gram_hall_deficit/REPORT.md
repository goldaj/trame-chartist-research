# GRAM · Mesurer ce qu’il reste à apparier avant la fermeture
Le déficit de HALLMATCH est le nombre de signes non neutres moins deux fois la taille du couplage maximal. L'écart entre nombres de hausses et de baisses ne suffit pas : deux hausses peuvent concourir pour la même baisse, même si chaque signe a au moins un voisin. Le compteur peut être lu avant qu’un mot ferme, sans connaître sa longueur finale.

L’oracle par sous-ensembles confirme le couplage maximal sur **32 768 préfixes synthétiques** ; 126 ont un déficit malgré un nombre équilibré et aucun sommet isolé. Le choix glouton de la première arête perd une paire ou davantage dans 130 préfixes. La première frontière d'origine est reproduite sur 4 096 mots.

Pour un éventuel pilote ouvert, comparer le déficit aux simples comptes de signes et de sommets isolés, à fenêtre/même repère ; ne pas substituer une proximité future. Deux répétitions identiques, aucun score BTC. Rejouer : `PYTHONPATH=. python research/trame_parallel/gram_hall_deficit.py`.
