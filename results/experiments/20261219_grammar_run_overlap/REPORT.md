# Deux fenêtres chevauchantes : ne compter chaque pas qu’une fois

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux exécutions identiques de `node replay.js`. Sur **137 781** couples issus de 6 561 chemins, la fusion avec recouvrement connu reproduit les six champs du balayage direct sans écart. L’accolement naïf surestime le maximum dans **31 812** cas et ne le sous-estime dans aucun.

Une suite qui atteint les deux parties exclusives couvre nécessairement toute la zone commune. Il faut donc que les deux suites de bord, de même signe, couvrent le chevauchement de largeur k ; on retire alors k du total. Exemple : deux fragments de cinq pas positifs avec deux pas en commun donnent 8, pas 10. Quand les deux suites n’atteignent pas ensemble les parties exclusives, le maximum d’un fragment suffit.

Conditions : mêmes pas sur le même flux dans la partie commune, deux fragments déjà clôturés, bornes du recouvrement connues. Le résumé ne valide pas l’identité des données d’entrée. Contrôle d’encodage seulement, aucun score ou accès à la réserve.
