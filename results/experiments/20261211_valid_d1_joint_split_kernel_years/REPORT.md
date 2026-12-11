# VALID · Le gain de capacité change de signe avec la période d’entraînement

À représentation et cohortes fixes, **128 fréquences contre le Ridge linéaire : +0,848 point** sur TRAIN 2013+ (55 corrections / 36 dégradations), mais **−0,671 point** sur 2015+ (70/88). Le cap de 128 n’est donc pas meilleur par principe. Face à TWIN, le modèle à 128 et TRAIN long contribue négativement dans les cinq années de test, pour **−1,195 point** au total. Face au volume retardé à capacité identique il perd aussi dans les deux entraînements (**−0,076 et −0,178 point**).

Poids d’équilibre fixés sur les 1 826 dates, aucune sélection d’année ni réestimation. Deux lectures identiques et réserve fermée. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_joint_split_kernel_years.py) · [Métriques](metrics.json)
