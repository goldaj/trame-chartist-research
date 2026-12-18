# BTC H+1 — rang complet des cinq blocs, développement seulement

Sur la même grille H+1 que l'audit des cinq blocs, les quatre différences adjacentes en signes laissent plusieurs ordres indiscernables. Tester une représentation identifiant l'ordre entier pour des blocs distincts, sans revenir sur les scores de 2020–21.

- **Cohortes :** ajustement 2017–18 ; développement chronologique 2019 seulement, sans mesurer 2020, 2021 ou 2022–26. Couper la banque au niveau des origines et ne charger que les fichiers Bitstamp 2017–19. Vérifier les cibles 2019 directement par les clôtures.
- **Base :** décision CUT et correction logistique (offset log-cotes CUT moins prior, intercept non pénalisé, ridge 0,003, normalisation ajustement seulement). Les contrôles reçoivent le même contenu canonique des triples indépendant de l'ordre.
- **Armes :** sac seul ; signes adjacents du test des blocs ; rangs centrés 0…4 pour chacune des cinq positions, séparément par rendement signé et variation totale ; même bras de rangs avec permutation individuelle fixe des blocs par origine (graine 28731). En cas d'égalité, rang moyen des ex æquo ; sinon la suite de cinq rangs code la permutation sans ambiguïté.
- Sanity check : les 120 permutations de cinq valeurs distinctes sont toutes séparées ; les ex æquo ont le même rang, sans casser la symétrie du sac témoin.
- **Lecture :** balanced accuracy, réparations, dégradations ; borne unilatérale 95 % avec bootstrap par blocs disjoints de sept jours, 2 000 tirages, graine 28732. Pas de test confirmatoire ou de substitution du meilleur score de 2020–21. Exiger un gain contre CUT, sac, signes et permuté pour poursuivre vers une confirmation préspécifiée sur des dates indépendantes ; zéro promotion directe.
