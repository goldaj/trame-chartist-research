# Quotient légal de la position relative des pairs

Diagnostic exact, sans données marché. 1 296 configurations synthétiques, 5 184 vérifications de cellules cible, 31 104 vérifications de covariance par permutation, deux replays identiques. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

## Alphabet d'une cible

Le signe s=1 signifie rendement brut >1 et s=0 signifie <=1. k est le nombre de signes positifs parmi les trois autres actifs. p=0 ssi strictement inférieur à tous, p=2 ssi strictement supérieur à tous, p=1 sinon (égalités comprises).

| s | k=0 | k=1 | k=2 | k=3 |
|---|---|---|---|---|
| 0 | 0,1,2 | 0,1 | 0,1 | 0 |
| 1 | 2 | 1,2 | 1,2 | 0,1,2 |

Les exclusions découlent directement de l'ordre par rapport à 1 : tout rendement positif est strictement supérieur à tout non-positif. Toutes les cellules du tableau sont réalisées dans les fixtures exactes. **16 cellules légales sur 24**, donc si on ajoute le bit de dispersion, au plus 32/48. Un prior uniforme nominal met au moins un tiers de sa masse sur des états impossibles (sur cet alphabet nominal), non une fréquence de marché.

## Mot conjoint des quatre actifs

Un actif strictement sous tous les autres est exactement l'unique minimum global ; un actif au-dessus est exactement l'unique maximum. Si tous les signes sont égaux, les positions autorisées sont : aucun extrême unique, un minimum seul (4 choix), un maximum seul (4), ou les deux distincts (4×3). Cela fait 21 pour chacun des deux mots de signes unanimes. Chacun se réalise par égalité entière, un extrême distinct et trois valeurs égales, ou deux extrêmes distincts et les deux autres égaux au milieu, trois niveaux dans le même groupe de signe suffisant.

Si les signes sont mixtes, le minimum appartient nécessairement au groupe non positif, le maximum au groupe positif. Pour un groupe de taille m=1 l'extrême unique est obligatoire (1 choix). Si m>1, il y a m choix d'unique extrême plus le cas d'extrême partagé (m+1 choix). Les choix du minimum et du maximum sont indépendants parce qu'ils se trouvent de part et d'autre du seuil de signe. Ainsi les mots de signes de largeur 1 ou 3 admettent 4 configurations de position chacun, ceux de largeur 2 en admettent 9. Au total `2×21 + 8×4 + 6×9 = 128` mots signés-positionnels possibles, et tous figurent dans les fixtures. Comparer à l'alphabet naïf 2^4×3^4=1 296 mots. Les états de comptage relatifs sont redondants une fois les quatre signes connus.

Cette réduction est déterministe, pas une preuve d'intérêt pour la direction future ni une justification de l'échangeabilité. L'exécution du test de dispersion n'est pas modifiée et aucun lissage n'est retuné. Aucune donnée marché lue ou prédiction produite ; aucune nouvelle mesure de BA.
