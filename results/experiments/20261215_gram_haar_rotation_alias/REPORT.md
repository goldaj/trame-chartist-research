# GRAM · La rotation de six heures ne change pas l’information Haar

Les sept contrastes du [pilote H1](../20261215_h1_signed_haar_tree/REPORT.md), plus le total, décrivent exactement un espace de **rang 8** : les vecteurs constants sur chacune des huit tranches de trois heures. Une rotation de **0, 3, 6, 9, 12, 15, 18 ou 21 heures** ne fait que permuter ces tranches. Empiler les deux bases conserve le rang 8. Pour toute autre rotation, le rang conjoint est **15**, et les deux représentations n’ont en commun que le total comme direction d’information linéaire.

La matrice de passage dans le groupe alias est vérifiée exactement ; avec les longueurs de ligne appropriées, elle est orthogonale. L’échelle du mouvement absolu global est préservée par rotation. Le scaler appris coordonnée par coordonnée peut toutefois modifier la régularisation dans le modèle de marché : cela explique pourquoi aucune égalité numérique stricte n’était affirmée, même quand les décisions étaient identiques.

Deux chemins opposés d’amplitude absolue identique se compensent dans un même paquet de trois observations : le jeton initial et le total se confondent, mais une rotation d’une heure les sépare. Le prochain témoin de phase doit donc décaler d’une heure, pas d’un multiple de trois. C’est une preuve de représentation, pas une preuve de signal prédictif.

Rejouer `python check.py`, arithmétique rationnelle, aucune donnée d’actif ni réserve.