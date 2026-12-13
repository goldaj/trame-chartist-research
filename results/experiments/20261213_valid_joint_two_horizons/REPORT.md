# VALID · 80 % de puissance par horizon n’est pas 80 % de puissance conjointe

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/3b45cff7191c676c1901860148182e5369c0e310) · [Code](check.py). Deux exécutions identiques, aucun cours lu.

| Puissance H+1 / J+1 | Minimum sans hypothèse de dépendance | Si indépendants | Maximum |
|---|---:|---:|---:|
| 80 % / 80 % | 60 % | 64 % | 80 % |
| 80 % / 95 % | 75 % | 76 % | 80 % |
| 90 % / 90 % | 80 % | 81 % | 90 % |
| 95 % / 95 % | 90 % | 90,25 % | 95 % |

Pour l’événement « les deux tests passent », les bornes exactes sont max(0, pH+pJ−1) et min(pH,pJ). Le produit n’est justifié que sous indépendance, non supposée ici. À 95 % chacun le produit est 90,25 % (le script arrondit à une décimale). Dans le cas d’école iid à vrai 62 %, passer de 80 à 90 % de puissance par horizon donne 3 687 → 5 097 observations (+38 %), avec approximation normale, classes équilibrées et rappels égaux. À J+1 cela correspondrait à 10,1 → 14,0 ans au rythme d’une observation quotidienne, **sans pertes ni dépendance**. Ce ne sont ni des minima ni des durées prescrites : les blocs et la stabilité de la population restent à qualifier.

**Risque de conclure à tort :** pour l’unique revendication conjointe « les deux dépassent le seuil », à une lecture prévue, il faut que les deux tests passent. Si au moins un horizon est au seuil ou en dessous, une conclusion conjointe erronée implique le rejet de ce null vrai ; elle a donc une probabilité au plus égale au niveau de ce test, sans hypothèse sur le lien entre horizons ([Berger et Hsu, théorème 1](https://www.public.asu.edu/~rlberge1/papers/statsci96.pdf)). Cela ne veut pas dire que les deux intervalles forment une région de confiance simultanée à 95 %, ni que l’on peut multiplier les candidats, annoncer le premier horizon favorable ou consulter la fenêtre plusieurs fois sans correction ([audit des lectures répétées](../20261212_valid_repeated_confirmation_looks/REPORT.md)).

Usage : conserver un candidat gelé, un horizon et une échéance spécifiés pour chaque test, puis annoncer séparément les résultats descriptifs et la décision conjointe. Ne pas élargir ni ouvrir la réserve. Aucun score de confirmation calculé.
