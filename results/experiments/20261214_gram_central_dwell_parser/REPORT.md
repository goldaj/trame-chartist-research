# GRAM — Deux observations centrales ou un séjour ?

Les fenêtres `− 0 − 0 +` et `− − 0 0 +` ont les mêmes histogramme et durée. Le témoin qui compte deux lettres centrales déclenche dans les deux cas. Le candidat certifie un séjour de deux tranches contiguës seulement dans le second. Une lettre manquante produit un ensemble d'états, jamais un 0 implicite. La fermeture est possible dès qu'un état absorbant est atteint, certaine quand tous les états compatibles y sont.

L'automate concorde avec l'énumération indépendante sur **16384** mots et **131072** préfixes ; 6812 mots ont deux bornes différentes, en comptant les fermetures qui peuvent ne jamais se produire. Sur 2187 mots complets, le témoin clôt plus tôt 84 fois et le candidat clôt 384 fois. Aucun calcul en temps continu : deux lettres contiguës ne veulent dire deux minutes que si les tranches ont été définies en minutes valides. Une borne certaine d'occurrence ne certifie pas rétrospectivement la date ni le sens si des tranches sont inconnues.

Prochain test de support : produire des lettres à horaire fixe, compter si cette exigence distingue de vraies fenêtres à durée et histogramme identiques. Ne pas répéter des ticks dupliqués pour fabriquer du temps. Aucun marché ni ajustement ici. Protocole `59cc133bb29fa934db9972a8a5c876ce94f3a929`, rejeu `python run.py`.
