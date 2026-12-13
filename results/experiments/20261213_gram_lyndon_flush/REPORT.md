# GRAM : une segmentation canonique peut réécrire le passé

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions passées. La factorisation de [Lyndon, algorithme de Duval](https://doi.org/10.1016/0196-6774(83)90017-2), décompose un mot en facteurs lexicographiques ordonnés. L'oracle local énumère toutes les partitions et vérifie leur unicité indépendamment de l’implémentation rapide.

Sur **2 187 préfixes à sept symboles**, **697** (31,87 %) perdent une frontière strictement interne pour au moins un prochain symbole. Parmi les 6 561 prolongements d’un symbole, 1 146 effacent une telle frontière. Il ne suffit donc pas d’émettre tous les facteurs sauf le dernier du préfixe.

Une sentinelle `−1` réservée, plus petite que tous les symboles ordinaires, protège les facteurs du bloc : un facteur qui commencerait avant la sentinelle et l’inclurait admettrait une rotation commençant par `−1`, strictement plus petite. Prendre les factorisations à gauche et à partir de la sentinelle donne bien une suite décroissante, puisque le premier facteur de droite commence par `−1`. Zéro modification du bloc précédent sur les **19 683** prolongements testés. Un marqueur usuel `0` ne suffit pas : **1 973 préfixes** gardent au moins un prolongement destructeur. Exemple : sept zéros, puis le marqueur 0 et les symboles 0,1, fusionnent en un seul facteur.

Pour TRAME : un bloc peut émettre à l’instant où un événement causal déclenche la sentinelle, pas au moment des frontières internes calculées a posteriori. Si ce délai est élevé, le comparer à une fenêtre fixe de même âge, à un symbole ordinaire servant de faux marqueur, et à un témoin qui émet aux mêmes moments mais ignore la factorisation. Aucun prix, modèle ni score.
