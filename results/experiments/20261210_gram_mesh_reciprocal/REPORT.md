# GRAM · Retour par répétition et retour par réciprocité n’ont pas les mêmes fenêtres

Sur les **262 144** mots de neuf signes (quatre symboles), les deux règles ferment 6 444 fois chacune, mais seulement **2 112** sur les mêmes préfixes. Répétition seule : 4 332 mots. Réciprocité seule : 4 332. Aucune des deux : 251 368. Une couverture identique en agrégat peut donc masquer un changement substantiel de fenêtres.

Exemple : le premier fragment [0,0,0,1] ne contient que l’arête 0→1. Le second fragment [0,0,1,0,1] ferme en réciprocité via 1→0 ; [1,0,0,1,0] ferme en répétition via 0→1. Le graphe du premier fragment est figé ; le témoin récent seul ferme avant ou au même moment. Égalité des densités sur l’énumération équiprobable, pas garantie sur les marchés. Deux replays, pas de fit ni d’accès aux cours. Pour un essai, comparer à taille de fragment et champs terminaux appariés.
