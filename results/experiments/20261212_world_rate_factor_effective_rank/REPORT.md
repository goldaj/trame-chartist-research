# Monde : neuf champs de taux, six dimensions algébriques, 248 éditions utilisées

Sur 249 transitions du Trésor américain en 2021 (variation en points de base ; passage méthodologique exclu), les six variations nominales et réelles gardent le rang 6. Les trois compensations sont exactement leurs différences. Les neuf colonnes ont encore le rang 6. Le rang effectif centré/réduit vaut 2,395 sans compensation et 3,135 avec ; le changement reflète la géométrie des colonnes et leur pondération, **pas** de nouvelles observations. Rang effectif des neuf champs par trimestre : 3,063 / 3,246 / 2,766 / 3,166.

Garde +30 h et expiration 96 h : 8 610/8 760 heures admissibles (98,3 %), seulement **248 éditions nouvelles utilisées**; 18 à 96 heures par édition, médiane 24. Le rang effectif des neuf champs tombe à 3,110 après répétition horaire. Taille de Kish des seuls poids d'exposition = 181,1 éditions uniformément pondérées ; ni cette mesure ni le rang ne sont des estimations d'indépendance statistique. Aucune cote BTC ni étiquette lue, aucun score.

Recommandation au prochain pilote : tester *bases alternatives* de dimension constante (nominal/réel contre réel/compensation) et non l'ajout naïf de 3 champs dépendants comme trois sources nouvelles. Égaliser le poids par édition lors de l'ajustement et conserver les heures pour le score apparié. Séparer bloc macro et indicateur d'âge/disponibilité.

Sources officielles épinglées SHA-256 dans `check.py` : archives du [Trésor américain, courbes nominales et réelles](https://home.treasury.gov/resource-center/data-chart-center/interest-rates). Reproduction : `OPENBLAS_NUM_THREADS=1 python check.py chemin_xml_2021`.
