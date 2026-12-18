# BTC H+1 — seuil équilibré après révélation de la bougie

Hypothèse : une partie des erreurs communes tient à la position du seuil du CUT, plutôt qu'à l'ordre des tokens. Ne modifier ni les probabilités gelées ni leur ordre : en H+1, comparer un seuil choisi sur le logarithme du rapport de cotes CUT / prior à la règle de base seuil zéro.

- Sept seuils fixes −0,45, −0,30, −0,15, 0, +0,15, +0,30, +0,45. Score strictement supérieur pour hausse ; égalité de scores : seuil de plus faible valeur absolue, puis de plus faible valeur. 
- Ajustement de référence : 2019 uniquement. Témoin fixe : retenir le seuil maximisant la balanced accuracy sur cette année.
- Variante causale : à chaque origine de 2020/21, retenir le seuil maximisant la moyenne de la balanced accuracy de 2019 et des dernières 336 observations arrivées. Pour le seuil mobile, seule une cible dont la clôture est ≤ à l'origine est visible. Témoin à retard : retarder toutes les cibles supplémentaires de 24 h. Si l'une des deux classes ne figure pas dans la fenêtre, utiliser le seuil fixe. Garder mêmes origines et pas d'abstention.
- Connexions causales : si l'identifiant de trace t est la clôture cible, l'origine est t−3600, pas t. Les classes MONITOR sont reconstruuites à partir des prix de clôture de minute. Contrôler qu'un label jamais éligible ne change pas la décision produite à cette origine.
- Sorties : BA globale et par année, histogramme des seuils, corrections/erreurs introduites, borne inférieure unilatérale 95 % bootstrap apparié par semaines (2 000, graine 34151). Pour poursuivre, la variante doit battre CUT, fixe et retard en score, et avoir une borne positive contre CUT. Ne pas modifier le protocole après lecture. La réserve 2022–26 reste fermée et ne peut pas servir au calibrage.
