# H+1 · Connaître l’échelle du token précédent ne rend pas les seuils prédictifs

**8 759** heures 2021, TRAIN 8 726 heures 2020. CUT **53,813 %**, lecture continue **53,837 %** (borne inférieure −0,330 point), l’amplitude précédente seule **53,594 %**. Triplets : **53,453 %** brut, **53,610 %** normalisé au bloc courant, **53,232 %** si le bloc précédent dicte la normalisation, **53,133 %** avec la veille. Le seuil de l’heure précédente change 369 directions contre le triplet brut ; face à CUT, 184 réparations et 235 nouvelles erreurs, borne inférieure −1,079 point. Rien ne dépasse la référence de façon robuste.

La corrélation des log-échelles adjacentes baisse de **0,489 à 0,390** entre TRAIN et MONITOR (veille : **0,371 à 0,277**). Une persistance partielle est donc présente, mais ne suffit pas à transporter le gain de la fixture vers la direction réelle. Aucun signal retenu. Rejouer `python run.py CUT_NPZ DOSSIER_BITSTAMP` ; fenêtres strictement passées et réserve intacte.
