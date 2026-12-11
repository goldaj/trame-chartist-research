# D1-1186 · Repères Nyström à représentation quotidienne fixe

Port H1-1287 du décodeur sur les onze champs H1 de D1-1165 (72 bougies horaires agrégées en 3 jours), **pas de M1 à J+1**. Même date de décision, t−2 jours, UTC sans trous, 1 826 jours comparables, TRAIN 2013–16 et 2015–16, embargo 20 jours. Noyau gaussien 64/256 repères équidistants chronologiques du TRAIN, gamma 1/11, clamp ±4 standardisé, seuil propre 1e−8 et L2 .01 en espace noyau. Témoin linéaire et TWIN fixes, durée et agrégat grossier. Principal 256 sur historique long, aucun choix post-hoc.

Deux relectures CPU mono-fil, plafond 60 s chacune, UTC trois dates, réserve fermée, scores agrégés. Décodeur différent, pas de grammaire canonique de plus.
