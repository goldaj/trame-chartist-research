# VALID · Le témoin de phase échange exactement deux axes

Pour un bloc `a,b,c,d`, les axes sont A = `a−b−c+d`, B = `a−b+c−d`, C = `a+b−c−d`. Permuter les deux quarts du milieu fixe A et échange B avec C. Le témoin de H1-1314/D1-1213 est donc **une autre paire d’axes**, pas une destruction aléatoire du rythme. Une permutation des **deux derniers** quarts échange A et B : elle conserverait la date d’inversion et n’en ferait qu’inverser le sens, sans nouvelle grammaire.

Avec U = `a−b` et V = `d−c`, l’écart d’amplitude est `2 signe(UV) min(|U|,|V|)` ; la somme d’amplitude est `2 max(|U|,|V|)`. Toutes les identités sont vérifiées sur **625 blocs**. L’équivalence explique quelles comparaisons n’ajoutent aucun signal structurel ; elle ne prétend pas améliorer le score mesuré.

Deux lectures via le même JavaScript ; `node research/trame_parallel/valid_phase_basis_permutation.js`. Aucun fit ni réserve. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).