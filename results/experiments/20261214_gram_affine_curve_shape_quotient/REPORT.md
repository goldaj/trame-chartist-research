# GRAM · Trois résidus suffisent pour la forme de cinq maturités

Une courbe à 5/7/10/20/30 ans est déterminée, à niveau et pente près, par les **trois** écarts intérieurs à la droite joignant 5 et 30 ans. En effet, si deux courbes ont les mêmes écarts, leur différence égale sa droite d’extrémités en chaque point. Les trois différences entre pentes adjacentes encodent exactement le même quotient : si elles sont nulles sur une différence de courbes, toutes ses pentes sont égales.

Sur **3 125** courbes synthétiques, les deux codages donnent les mêmes **2 101** classes et passent 28 125 ajouts de niveau/pente. En gardant seulement le taux et son écart à 10 ans, **105** signatures apparaissent ; chacune confond des formes distinctes. Exemple : déplacer 7 ans et seulement 7 ans laisse les deux champs du 10 ans inchangés.

Conclusion limitée : sur ces maturités, étiqueter les deux codages comme signaux indépendants compterait la même forme deux fois. Ajouter deux résidus au 10 ans conserve davantage de représentation, pas forcément davantage de signal. Aucune courbe réelle et aucun score. `node run.js` · [Protocole](PROTOCOL.md) · [Métriques et exemple](metrics.json).