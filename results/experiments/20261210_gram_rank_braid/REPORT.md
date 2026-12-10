# GRAM · Tresse de rangs sans chef commun

Durée cumulée, nombre d'épisodes et dernière apparition donnent trois classements stricts du même alphabet. Fermer quand chaque lettre passe par chaque rang dans ces ordres : une lettre recouvre le plus d'heures, une autre démarre le plus d'épisodes et la troisième est la dernière apparue, sans redondance sur les autres places.

Sur 531 441 mots : **96** coupes strictes (0,018 %), toutes à douze lettres ; **8 220** coupes quand seuls les trois premiers diffèrent (1,55 %), premières à huit lettres ; **312 546** si l'on demande seulement trois classements stricts. La contrainte latine ajoute 36 retards sur les 96 coupes communes avec le témoin trois premiers, mais supprime les 8 124 autres. Exemple `010102022221` : (durée, épisodes, récence) donnent les trois rotations d'un même ordre, premières coupes stricte et témoin à 12. Contrôles de préfixe et de renommage sur sous-échantillon fixe, deux énumérations identiques.

Écarter le bras strict à cet échantillonnage tant que la couverture de marché n'est pas établie ; si on examine le principe des trois chefs distincts, comparer à la seule coexistence au masque apparié. Aucun marché, aucune prévision. Rejouer : `node research/trame_parallel/gram_rank_braid.js`.
