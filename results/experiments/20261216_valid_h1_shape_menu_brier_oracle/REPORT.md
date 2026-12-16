# VALID — À H+1, on peut améliorer la probabilité sans changer la prévision de signe

| Erreur probabiliste moyenne (Brier, plus bas = mieux) | 2020 | 2021 |
|---|---:|---:|
| CUT | 0,244244 | 0,248220 |
| Moyenne causale des quatre probabilités | 0,244443 | 0,247906 |
| Moyenne des témoins | 0,244468 | 0,247856 |
| Meilleure probabilité par heure avec la réponse | 0,217116 | 0,219189 |
| Même oracle sur les témoins | 0,217178 | 0,219305 |

**71,0 % puis 57,2 %** du gain rétrospectif face à CUT vient d’heures où toutes les décisions ont le même signe : l'oracle choisit l'intensité de la probabilité. Ce gain n’est pas utile au score direction sans autre expérience. Le menu témoin atteint une décomposition similaire (71,7 % et 58,0 %). Avance de Brier de l’oracle réel de 0,000062 [−0,000416 ; +0,000575] puis 0,000116 [−0,000568 ; +0,000847]. Aucune amélioration reproductible du mélange causal sur les deux lots.

Deux lots de 8 760 heures, sans accès à la réserve. Rejeu avec les mêmes trois wrappers, parent et loader et mêmes empreintes que [le test directionnel apparié](../20261216_valid_h1_shape_menu_oracle/REPORT.md). Pas d’apprentissage nouveau ni de prix par cas.
