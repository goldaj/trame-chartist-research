# VALID · Deux barrières ne sont pas indépendantes

La différence des comptes ne laisse pas de trou intérieur dans le modèle à deux chemins, mais le **couple** des comptes peut manquer des points possibles pour chaque barrière prise seule. Si A bougies font varier seulement le haut, B seulement le bas et C les deux ensemble, un couple d’écarts en unités de deux (u,v) existe lorsque `max(0,u−A,v−B) ≤ min(C,u,v)`. Le partage du même ordre intrabougie fixe le troisième compte. Le calcul concorde avec le parcours exhaustif des états sur **32 768** préfixes ; sur **3 747/4 096** mots, au moins une combinaison du rectangle indépendant manque. Exemple : deux franchissements hauts et trois bas paraissent possibles séparément, mais ne se combinent pas dans la fixture fournie.

Rejouer : `node research/trame_parallel/valid_crossing_coupling.js`. Deux sorties identiques. Il s’agit du modèle réduit OHLC, pas du nombre réel de passages ni d’un test de prévision.
