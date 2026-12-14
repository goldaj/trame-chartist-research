# H1 — l'horloge ne suffit pas à recalibrer CUT jusqu'à 60 %

Sur 43 800 origines, CUT vaut **55,714 %**. En choisissant le seuil sur les réponses déjà connues, on obtient au mieux **55,731 %** avec un seuil global, **55,943 %** par année UTC, **56,468 %** par heure UTC, **58,189 %** par année × heure. Même le dernier modèle irréalisable prospectivement reste à 1,811 point de l'objectif. Une recalibration qui ne change pas l'ordre des scores au sein de chaque couple année/heure ne peut dépasser ce plafond sur ce lot.

Le témoin sans trous porte sur **26 280 heures, 2017–19**, sans imputation. Oracle année × heure : 58,477 % contre un oracle déplacé médian de 54,377 %. Ce décalage casse aussi la relation prévision–cible de CUT ; ce n'est pas une preuve de l'effet propre de l'horloge. Une comparaison conditionnelle à la marge serait requise pour l'attribuer. Aucune valeur de seuil n'est publiée, aucun candidat promu, aucune réserve ouverte.

Reproduction : `python h1_clock_threshold_ceiling.py` depuis la racine des sorties gelées. Deux cas synthétiques, dont égalité de scores.
