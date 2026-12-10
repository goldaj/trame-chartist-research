# GRAM · RANKTEAR : couper quand les deux classements ne se décomposent plus

On range les observations déjà reçues selon la première mesure, puis on lit leur classement dans la deuxième. Tant qu’un découpage récursif peut séparer chaque paire de paquets en « tous au-dessus » et « tous au-dessous », le mot reste ouvert. Le premier quartet 2413 ou 3142 le ferme ; il s’agit de la caractérisation classique des [permutations séparables](https://arxiv.org/abs/2310.08664).

Sur les **5 913 permutations** de longueur 1 à 7, le test par quartet et le test récursif s’accordent. À sept rangs, 3 234 sur 5 040 ferment dans la fenêtre. La séquence 1·2·5·4·3 et la séquence 1·4·2·5·3 ont les mêmes extrémités, les mêmes rangs et trois inversions ; seule la seconde ferme à cinq. Le témoin à arrivées de x hors ordre confirme que la frontière ne suppose pas de connaître un rang futur.

Pour le marché, une hypothèse serait d’opposer amplitude des corps et volume relatif. Les égalités doivent rester visibles et ne pas devenir des inversions arbitraires. La qualification ne montre pas que l’inséparabilité prédit la direction BTC. Aucun fit ; deux relectures identiques. Reproduction : `python research/trame_parallel/gram_ranktear.py`.
