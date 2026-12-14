# GRAM · Cinq états suffisent à fusionner des lots sans perdre le premier passage

Protocole préalable 13e0639fd09e95f19409f0329c56ad2130831d40. À l'état d'entrée parmi −2, −1, 0, 1, 2, le lot rend une sortie (signe, premier rang) ou un état final dans le même ensemble. Une sortie déjà observée est absorbante ; sinon on interroge le lot suivant à l'état final et on ajoute la longueur écoulée au rang d'une nouvelle sortie.

**59 049 mots, 295 245 entrées** : aucune contradiction pour l'identité vide, la coupe 4+6 ou les deux parenthésages de 3+3+4. Les premières visites relatives bornées à ±3 ne certifient pas 21 540 entrées (7,30 %). ±5 suffit dans ces hypothèses, parce que les cibles relatives à un état admissible sont comprises entre −5 et +5 et qu’un pas de taille un ne les saute pas. ±4 ne suffit pas : déplacer une pause du rang 5 au rang 6 conserve le bilan, les extrema et toutes les premières visites à ±4, mais change de 6 à 5 le premier temps de sortie quand le lot démarre à +2.

Une table n’autorise pas à faire arriver le résultat avant les observations nécessaires. On distingue rang historique du passage, longueur du lot et date de réception. Ce test donne une compression vérifiable, pas un score de prévision, et ne lit pas la réserve.
