# VALID — le neutre de l’or correspond au même cours de clôture malgré des échanges

Rejeu exact des **6 555 nouveaux blocs PAXG** à H+1. Les 592 neutres sont tous des **clôtures strictement identiques** à l’heure précédente. Zéro cas créé par l’arrondi de l’encodeur, volume non nul dans les 592, amplitude intrabougie non nulle dans 591. Le neutre ne signifie ni marché arrêté ni prix sans mouvement au cours de l’heure. Les horodatages sont alignés à la clôture du bloc cible de WORLDHOUR, pas à l’étiquette de prévision.

Le saut est datable : **4/744** clôtures neutres en juillet, **32/733** en août, **125/712** en septembre, puis 139/744, 134/720 et 151/734. Le changement est compatible avec un changement de granularité de cotation, à vérifier sur la grille exacte par mois avant d'invoquer un changement de marché. À probabilités de l’ancien décodeur gelées, Jensen donne au moins **×7,93 sur les odds binaires inconditionnelles** pour reproduire rétrospectivement la fréquence attendue. Cette borne n'est ni un réglage autonome ni une preuve hors échantillon.

[Protocole avant audit](https://github.com/goldaj/trame-chartist-research/commit/8e595253994a26a098ac82600f428586059205d0), fichiers déjà épinglés, deux sorties identiques. Aucun fit, prix brut ou accès à la réserve.
