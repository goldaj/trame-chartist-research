# GRAM · Les six ordres résistent rarement au masquage d’une seule lettre

On suit en parallèle les états qu’aurait atteints PERSPECTRUM si l’une des lettres observées avait été masquée. La frontière se ferme quand **tous** ces états sont acceptants, sans choisir le masquage après coup. L’oracle qui refait les suppressions lettre par lettre obtient les mêmes décisions.

Sur **59 049** fenêtres ternaires, seules **48** ferment (0,081 %, toutes à la dixième lettre), contre **14 994** avec PERSPECTRUM standard. Les mots AAABBCBACB et ABACBACBAB ont les mêmes comptes, longueur et extrémités. Le premier obtient les six ordres, mais pas de manière robuste ; le second les conserve quel que soit le symbole masqué. Deux occurrences de chaque classe sont nécessaires, pas suffisantes.

À cette borne, le verdict robuste seul serait un déclencheur très rare. Pour un futur essai, préférer le nombre de masquages dangereux comme champ d’un préfixe ouvert et séparer ce champ de l’effet d’une frontière. Ce travail synthétique ne mesure pas de fréquence BTC, ni de direction, ni de gain. Deux relectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/gram_perspectrum_guard.py`.
