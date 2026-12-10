# GRAM · La boîte, le polygone et le triangle donnent trois frontières
Les points cardinaux autour de l’origine forment un polygone qui la contient strictement. Tout triangle de trois de ces points a pourtant l’origine sur un côté. Exiger un triangle comme dans HULLGATE ferme donc plus tard, ou jamais. Inversement, les points (−2,1), (1,−2) et (−2,−2) traversent chacun des deux axes en projection, mais ne peuvent entourer l’origine car tous vérifient x+y<0.

Sur 255 sous-ensembles des huit directions de la grille, 161 passent la boîte, 131 le polygone, 125 le triangle. Sur 1 024 groupes synthétiques de huit points, les comptes sont 858, 770, 744. Le calcul du polygone par demi-plans et celui par écarts angulaires concordent. Les écarts ne sont pas un score de prévision, ils évitent de compter des règles géométriques réellement différentes comme de simples réglages.

Deux répétitions identiques. Rejouer : `PYTHONPATH=. python research/trame_parallel/gram_hull_quadrature.py`.
