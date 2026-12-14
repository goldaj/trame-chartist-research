# Le détail dyadique peut déplacer une frontière à cadence identique

Sur **4 096** mots de 12 signes, 53 248 vérifications de préfixe et les inversions de signe passent. Le parseur lit chaque paire uniquement après son deuxième signe, sans redécouper les tokens passés.

Les frontières diffèrent du découpage fixe sur 960 mots, du témoin de somme sur 1 792 et du témoin de cadence sur 968. Contrôle plus exigeant : même histogramme des bigrammes, mêmes sommes de chaque paire, même profil global des différences et mêmes frontières de cadence. Parmi **456** classes qui contiennent au moins deux mots, **224 (49,12 %)** restent séparées par une frontière différente, couvrant 544 mots.

Exemple : `-+-++-------` ferme à 4 et 10 ; `-++--+------` à 6 et 12, malgré ces quatre témoins identiques. Ce test prouve que l’ordre des contrastes est distinct des contrôles choisis, pas qu’il contient de l’information sur les prix futurs. Sur marché, comparer alignement pair/impair, témoin cadence et témoin d’ordre conservant le support ; une segmentation plus expressive ne mérite pas à elle seule une sélection. Reproduction : `node fixture.cjs`. Aucun prix, aucun score.
