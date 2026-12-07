# D1-305 FOURIERMAP — décodeur à coordonnées trigonométriques

Comparer la capacité d'un décodeur non bayésien à partir de la **même grammaire** : les quatre résumés TRISCOPE (net relatif, rang signé, persistance, concentration d'amplitude), sur 6, 24 et 168 rendements H1 terminant à la dernière clôture. Pas de nouveau corpus ni de recherche de réglage.

Bras Ridge résiduel à TWIN : 12 champs directs ; 24 coordonnées linéaires aléatoires ; 24 coordonnées trigonométriques cos/W et sin/W (12 projections normales fixes, graine NumPy 20261207, divisées par sqrt(12)). Pour le témoin linéaire appliquer la même échelle globale 1/sqrt(12) aux 24 projections, dont les 12 premières sont exactement les mêmes. Centrage des entrées appris en TRAIN seulement, écart type plancher 0,1. Comparer à TWIN, même lambda et seuil. Une transformation trigonométrique qui distingue deux entrées symétriques n'est pas une preuve de marché.

1 826 origines D1 2017–21 ; masque commun, embargo 20 jours, minimum 90 jours et repli TWIN. Vérifier lacunes, unité, futures valeurs, et budget de colonnes. Rapporter Brier et précision équilibrée, écarts appariés par mois, écart entre témoin linéaire et champs directs sans l'appeler ajustement à complexité égale. Deux sorties CPU identiques, réserve fermée.
