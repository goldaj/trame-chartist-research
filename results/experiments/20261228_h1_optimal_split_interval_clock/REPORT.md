# Transfert horaire · Horloge de séparation des intervalles d'optima

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/a1c5df97b0baf3af48c0972e2ca65c22fcb28f4b) · [Code](run.py) · [Agrégats](metrics.json) · [Pilote quotidien](../20261228_d1_optimal_split_interval_clock/REPORT.md)

**Aucun changement de décision utile :** les huit bras reproduisent exactement LAST à chaque origine de chacune des deux fenêtres H+1. 55,091 % BA en août-septembre 2019, 56,902 % en novembre-décembre 2019. Les différences de contenu et de ponctuation existent cependant : 758/674 codes DISJOINT différents de LEFT, 587/471 de UNIQUE, 664/637 de CLOCK-LAG, 1146/1170 de FIX4 et 180/167 de TOKEN-LAG (sur 1429 origines par fenêtre). Toutes les différences directionnelles, réparations, dégradations et bornes comparatives sont exactement nulles. L'horloge de rupture du domaine des optima ne se traduit pas en décision supplémentaire dans ce classifieur ; le résultat quotidien négatif ne se transforme pas en succès horaire.

## Contrôles

- 16 384 fixtures / 98 304 préfixes, 5 090 différences DISJOINT/LEFT et 6 160 déclenchements avant cap 8 : parité exacte avec la version JS quotidienne. Les minima obtenus par intersection et recherche exhaustive concordent. Vérification du décalage sur chaque bloc continu.
- 8 725 origines TRAIN 2018, 1 429 + 1 429 DEV, fichiers natifs vérifiés par 16 SHA, aucune imputation du mois d'octobre. Cibles t+1 fixes.
- Comptes des clôtures sur blocs : DISJOINT 1715, LEFT 1944, UNIQUE 1596, CLOCK-LAG 1714 (une dernière clôture ne peut être décalée dans le bloc suivant), FIX4 2907. Aucun de ces compteurs ne donne une précision du marché.
- Deux sorties identiques SHA-256 `91385c7d1d2644148db0c4126dbfde565df35d97f21f3f8df2abc7bee0a3d396`. 16 ajustements, aucun prix, poids ou prédiction individuelle publié. CUT gelé cité uniquement comme repère non apparié. Ne pas augmenter le nombre de variantes de seuil sur ce lot. Réserve fermée.
