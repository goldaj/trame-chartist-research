# Qualification d’un ratio macro annuel en temps réel

**Test synthétique, sans données de marché.** Avant d’exploiter un ratio annuel d’une série mensuelle (par exemple M2 ou inflation), le calcul utilise les deux mois calendaires exacts, dans leurs versions connues à l’heure de prévision. Il ne substitue pas un mois voisin. Un mois retiré n’est pas considéré comme une valeur nulle ni remplacé par le mois précédent. Un paquet de prévision ne remplace pas une observation.

Le seuil de 45 jours depuis la fin du mois est fixé pour ce test, non optimisé. Il mesure l’âge de l’observation, et non celui de sa révision. Illustration : une révision reçue à l’instant de prévision est arrivée il y a zéro heure, mais l’observation peut avoir 53 jours. La qualification l’exclut. Autre exemple : un ratio de +10 % devient +37,5 % seulement après réception de la révision du dénominateur, sans modifier la prédiction antérieure.

**Reproduction :** `node research/macro/monthly_vintage_ratio_20261218.mjs`, fichier gelé au commit `1bbcfcd5bc56ddb0193cee548bf94fabbdba98b6`. Sur Dot Cloud, les 13 contrôles du calcul ont passé, de même que les 13 du filtre de disponibilité importé. La réserve 2022–2026 n’a pas été ouverte. Aucun score H+1/J+1, aucune affirmation de couverture réelle ; le passage suivant nécessite des reçus historiques authentifiés et un protocole apparié.
