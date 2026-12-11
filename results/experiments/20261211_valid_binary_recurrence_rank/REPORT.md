# Le saut de mémoire n’a pas besoin d’être encodé deux fois

L’élimination binaire et l’énumération des coefficients concordent pour **2 048 préfixes**, avec 11 264 systèmes de rang testés. Sur **597 sauts**, dont **277 d’au moins deux retards**, le nouvel ordre vaut toujours `longueur du nouveau préfixe − ordre précédent` dans la fixture.

La longueur, l’ordre précédent et la voie qui saute suffisent donc à reconstruire cette composante de la fermeture testée. Ajouter à la fois l’ancienne et la nouvelle mémoire créerait un champ redondant sur ce support. Ce contrôle ne prédit pas la prochaine lettre et ne donne aucun score BTC.