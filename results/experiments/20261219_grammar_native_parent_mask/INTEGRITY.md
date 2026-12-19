# Bougie horaire mal appariée : une fausse certitude est possible

Le [rapport initial](REPORT.md) mesure la reconstruction lorsque les parents natifs sont connus bons : le [code](check.py) exige que haut, bas, clôture et volume de l’heure égalent ceux des minutes complètes. De plus, les deux variantes utilisent la même ouverture horaire connue. Les zéro exclusions sur le lot initial ne vérifient donc ni la robustesse aux mauvais appariements, ni la récupération d’une ancre perdue.

**Contre-exemple.** Seule la minute masquée franchissait le seuil haut. Un parent d’une mauvaise heure, sans franchissement, reste compatible avec les minutes visibles et conclut à tort qu’il n’y a jamais eu de franchissement.

**Vérification synthétique.** Énumérer les 256 chaînes de quatre minutes sur {aucun contact, haut, bas, les deux} et masquer tour à tour chacune des quatre positions. Pour chaque possibilité à la position masquée, conserver les chaînes dont l’union des contacts égale celle du parent fourni, puis réunir les premiers contacts possibles (les deux contacts simultanés gardent les deux directions possibles). Le vrai parent n’exclut aucun vrai premier contact sur 1 024 omissions. Sur 3 072 parents volontairement erronés, 2 800 sont rejetés, 272 restent compatibles et 50 donnent un singleton entièrement faux ; dans les 50 cas, sans parent, l’issue restait ambiguë. Ce n’est pas un taux d’erreur réel.

**Pour un lot distinct.** Utiliser H1 natif et M1 natif, compter les désaccords avant exclusion, essayer comme témoin le parent de l’heure précédente, et traiter l’ouverture masquée séparément. Si provenance, correspondance d’heure ou disponibilité du parent ne sont pas établies, ne pas convertir une ambiguïté en singleton. Aucun nouveau backtest ni accès à la réserve.
