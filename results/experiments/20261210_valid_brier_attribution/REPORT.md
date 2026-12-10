# VALID · Une meilleure probabilité ne garantit pas une meilleure direction
**J+1, BRIDGE-UNION :** les 73 changements de direction réparent 23 erreurs et en créent 50. Ils détériorent ensemble le Brier de 0,0000832 ; les jours où le modèle conserve le sens de TWIN l’améliorent de 0,0001118. Au total le Brier s’améliore légèrement (0,0000286), alors que la précision équilibrée perd 1,475 point. Inverser les bougies ne résout pas la divergence : 22 corrections et 49 dégradations.

**H+1, LOOP-CARRY :** 151 corrections, 157 dégradations. Les 308 changements modifient à peine le Brier total ; environ 97 % du petit gain net vient des 43 492 décisions conservées. Pour le témoin retardé, le gain de Brier vient lui aussi principalement des décisions inchangées.

Interprétation : suivre séparément la qualité des probabilités et la direction, et ne pas sélectionner une grammaire sur un écart de Brier pour l’objectif de 60 % directionnel. Décomposition descriptive des résultats gelés, aucun seuil repris ni fit. Deux lectures concordantes des rejouages. Rejouer : `python research/trame_parallel/valid_brier_attribution.py NPZ_H1_962 NPZ_D1_873`.
