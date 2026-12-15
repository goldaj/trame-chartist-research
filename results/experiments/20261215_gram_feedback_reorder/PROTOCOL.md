# GRAM — Distinguer ordre de réception et ordre des événements après révélation

Fixture sans marché, sans fit, sans réserve. Après quatre événements d’origine (0..3), leurs étiquettes peuvent être reçues hors ordre ; elles sont toutes utilisables à leur réception mais ne doivent jamais retoucher les prévisions déjà émises. Si une syntaxe prétend décrire une chaîne dans l’ordre des bougies, la mise à jour dans l’ordre des réceptions peut être un autre modèle.

Grille exhaustive : 16 suites de signes × 24 permutations de réception × 4 points de contrôle (après chacune des quatre réceptions, avant toute nouvelle réception). Même quantité d’étiquettes maturées par bras. Aucun réordonnancement de la file réalisée.
- Récence d’arrivée : état récurrent (s gets s/3 + 2y/3), initialisé à 0, dans l’ordre des réceptions.
- Récence de marché : réapplication de la **même** règle aux seules étiquettes connues, ordonnées par origine ; les absentes sont des trous, ni nulles ni imputées. Aucun effet sur les états déjà émis.
- Témoin sans ordre : somme des signes observés. Témoin positif : réceptions par ordre d’origine, les deux bras doivent être identiques.
- Mesures : nombre de divergences du signe de l’état (ne pas l’interpréter comme un score) à tout point et au dernier ; mutation de toutes les étiquettes encore non reçues au point de contrôle aucune divergence autorisée dans les états déjà calculés. Séparer « ordre de marché parmi valeurs connues » et trajectoire complète inconnue. Conclure sur le risque de confondre deux modèles, pas sur leur mérite prédictif.
