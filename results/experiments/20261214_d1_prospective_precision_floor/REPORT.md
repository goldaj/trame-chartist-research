# J+1 — le score observé requis dépasse le seuil à confirmer

À titre d'illustration **iid et sans données de marché**, avec une précision observée identique dans les deux classes, il faut 76/100, 140/200, 332/500, 644/1 000, ou 1 262/2 000 cas corrects pour que la moyenne des deux bornes Clopper–Pearson à 97,5 % soit ≥60 %. Avec 800 et 1 000 cas par classe, le seuil illustratif est 63,275 %. Une asymétrie de 20 points ne change pas la conclusion ; à 100 jours simulés elle change le seuil discret de 76 à 74 %.

Le calcul ne fixe pas une taille nécessaire universelle et ne se substitue pas aux blocs chronologiques préspécifiés. Il explique pourquoi un sous-lot à 62,77 % sur 43 origines ne valide rien. Aucun score exploratoire ajouté, aucune réserve ouverte. Reproduction : `python d1_prospective_precision_floor.py` (SciPy).
