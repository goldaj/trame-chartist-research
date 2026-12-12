# VALID · Quand l’orientation d’une boucle se réduit à ses deux derniers gestes

[Code](check.mjs) · [Parseur H+1](../20261212_h1_loop_erased_orientation/REPORT.md) · [Transfert J+1](../20261212_d1_loop_orientation_chorus/REPORT.md). Audit exhaustif de tous les chemins sur la grille carrée, à premier retour à l'origine et sans revisiter auparavant un autre point, jusqu'à huit gestes non nuls. Sans données de marché ni nouvel ajustement.

| Longueur | Chemins | Suffixes de deux gestes compatibles avec deux orientations, à longueur fixée |
|---|---:|---:|
| 2 | 4 | 0 |
| 4 | 8 | 0 |
| 6 | 24 | 4 |
| 8 | 112 | 12 |

Sur un aller-retour, l'aire est nulle. Sur un carré à quatre gestes, les deux derniers gestes déterminent l'orientation **si la clôture à quatre est déjà connue**. Sur les boucles plus longues, le même suffixe peut fermer dans les deux sens. Exemple en huit gestes, 0=est, 1=nord, 2=ouest, 3=sud : `12233010` et `33321110` finissent toutes deux par `10` mais ont des orientations opposées. Dans l'énumération, le signe de l'aire et celui de la somme des quarts de tour coïncident toujours.

Le bon témoin si la famille est reprise doit donc conserver l'information de clôture et de longueur, pas seulement la cadence. Suffisance à quatre gestes ne veut pas dire que deux gestes détectent la clôture. Aucun nouveau score BTC ni prétention de gain ; les deux essais restent négatifs.
