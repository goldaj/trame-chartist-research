# VALID : conserver le recouvrement dans les témoins d'oracles

Protocole [pré-enregistré](PROTOCOL.md), code [check.py](check.py). Rejeu : `python check.py`, assertions passées. Fixture exhaustive sans dépendances, données de marché, ni ouverture de la réserve.

| Recouvrement des deux palettes (chacune 4 origines sur 8) | Union | Erreurs couvertes en moyenne si placement aléatoire | Écart-type |
|---|---:|---:|---:|
| Identique | 4 | 2 | 0,756 |
| Intersection de 2 | 6 | 3 | 0,655 |
| Complémentaire | 8 | 4 | 0 |
| Permutations indépendantes des palettes | Variable | 3 | 0,742 |

Le témoin indépendant déplace l'espérance d'une correction dans les deux cas extrêmes. Même quand sa moyenne coïncide (intersection 2), sa dispersion est trop large. Une union complémentaire couvre toutes les erreurs, même quand aucun des deux candidats n'apporte de discrimination. D'où la distinction entre **couverture**, **concentration d'erreurs à couverture fixée** et **correction réalisable à t**.

Pour interpréter les plafonds : fixer support, classe ou poids utilisés, et conserver la matrice des désaccords en permutant les lignes ensemble, plutôt que rééchantillonner chaque colonne. Sur une série temporelle la fixture ne justifie pas une permutation uniforme ; prévoir des blocs ou rotations synchrones sur des strates pertinentes et signaler leurs limites. Aucun changement de CUT/TWIN.
