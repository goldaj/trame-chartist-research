# GRAM · Les parenthèses de deux canaux ne se ferment pas toutes pareil

`A+ B+ B− A−` ferme un bloc imbriqué ; `A+ B+ A− B−` a les mêmes comptes, mais ses fermetures croisées invalident le bloc. Une pile qui efface les types accepte les deux. Une donnée absente casse le bloc et un suffixe futur ne change pas la première clôture.

Sur **65 536** mots de huit événements, le parseur typé ferme **2 198** fois et le témoin sans types **16 384** fois. L'ensemble typé n'est pas un sous-ensemble : **528** mots ferment seulement après réinitialisation du parseur typé. Enlever l'identité change donc aussi le chemin du parseur, pas seulement la sortie finale. Un témoin supplémentaire devra garder les mêmes réinitialisations pour attribuer un effet à la seule identité. Le test de permutation A/B garde le temps, change le type extérieur.

Deux lectures identiques avec le même JavaScript ; reproductible par `node research/trame_parallel/gram_nested_typed_pairs.js`. Aucun ajustement, pas de score marché. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).