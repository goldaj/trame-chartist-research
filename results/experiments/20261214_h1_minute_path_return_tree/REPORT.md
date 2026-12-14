# H+1 : le petit arbre n'exploite pas les frontières de retour

Sur 8 759 origines MONITOR, les quatre représentations donnent **exactement les mêmes décisions**, **53,362 % contre 53,813 % CUT** (159 erreurs corrigées, 198 nouvelles), AUC de correction **0,523**. Chaque arbre conserve sept feuilles et n'utilise effectivement que les extrema et la marge CUT : les colonnes représentant ordre, première traversée et retour, réel ou inversé, n'apparaissent dans aucune coupure. Ce résultat va au-delà d'une parité de scores : différence de décisions égale à zéro dans le rapport.

On ne peut pas conclure que tout modèle non linéaire ignorerait ces variables ; cette capacité et cette règle de décision ne les exploitent pas au-delà des caractéristiques simples. Pondération de la cible d’erreur à l'équilibre hausses/baisses d'après TRAIN, pas de recherches de seuil ni de réserve. Le score reste directionnel, pas le Brier du correcteur.
