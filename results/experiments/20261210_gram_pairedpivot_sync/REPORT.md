# GRAM — deux pivots miroirs peuvent-ils fermer ensemble ?

Sur neuf rangs distincts, les deux orientations ferment au même instant dans **63 806 / 362 880** fenêtres (17,58 %). Avec un symbole d'écart admis : **138 686** (38,22 %). Une seule orientation suffit sur 353 648 fenêtres. Le témoin à ancres libres ferme simultanément dans 119 088 cas. Le plus court exemple strict de simultanéité trouvé est **[1,3,0,4,2]**.

**Blocage exact avec un alphabet de quatre rangs.** Chaque témoin strict a besoin de quatre hauteurs distinctes. Dans le sens montant, le dernier symbole de clôture est le minimum ou le troisième rang. En miroir, c'est le second rang ou le maximum. Les ensembles sont disjoints : aucune simultanéité n'est possible quelle que soit la longueur, comme le confirme l'énumération de 65 536 mots. Décaler d'une lettre en laisse 240, et deux ancres libres peuvent simultanément fermer 12 186 fois.

Ne pas tester la coïncidence stricte avec un alphabet de quatre niveaux ou moins : ce serait une impossibilité structurelle, pas un échec du modèle. En revanche, cinq niveaux suffisent au témoin. Vérifications de préfixe et deux exécutions identiques ; `node research/trame_parallel/gram_pairedpivot_sync.js`. Aucun prix ni score directionnel.
