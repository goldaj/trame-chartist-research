# GRAM — Une distance déplacée d’un cran

Deux énumérations concordantes. Parmi 512 mots ancrés à leur premier pic, 192 ferment (37,5 %) : 76 à huit, 52 à neuf et 64 à dix. À longueurs 8/9/10, on obtient 7/7/23 paires de classes non miroirs. Exemple minimal `10001011` et `10001101` : une paire est décalée de 6 à 5 et tous les autres comptes sont identiques. À longueur dix, 31 classes ont une seule frontière de fusion possible, 6 en ont deux et une en a trois.

La variante est bien plus fréquente sur la fixture que l’identité exacte (1,56 % dans l’autre expérience, avec un plafond différent). Cette différence suggère un port causal, pas un gain prédictif. Contrôles : durée/nombre constants et ablation du cran ambigu, seuil d’apprentissage par motifs. Aucun ajustement ni accès à la réserve.
