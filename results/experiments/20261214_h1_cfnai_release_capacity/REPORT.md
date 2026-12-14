# H+1 : même une garde généreuse autour du CFNAI plafonne à 58,838 %

35 éditions appariées, **43 800 origines** CUT, 55,714 % équilibré. Score maximal hypothétique en corrigeant chaque erreur dans la fenêtre et n'ajoutant aucune erreur :

| Horloge | 24 h : origines / erreurs / plafond | 72 h : origines / erreurs / plafond |
|---|---|---|
| Minuit local après la date certaine | 840 / 410 / 56,651 % | 2 520 / 1 142 / 58,325 % |
| Publication nominale arrondie | 840 / 380 / 56,586 % | 2 520 / 1 133 / 58,307 % |
| Union | 1 365 / 634 / 57,165 % | 3 045 / 1 366 / 58,838 % |

525 heures propres à la garde nominale pour chaque durée ; elles ne sont pas prouvées indisponibles ni prouvées reçues. L'édition réelle conservatrice 24 h est légèrement au-dessus du P95 de son témoin de calendrier (56,615 %), mais 72 h reste dans sa plage (P5–95 58,175–58,338 %). Ce sont des plafonds à choix parfait, pas un effet directionnel. La couverture seule ne peut atteindre 60 % pour ces fenêtres, même avec union ; cela ne borne pas les signaux de régime long.

Rejeu `python check.py <CFNAI_realtime_officiel.xlsx> <CUT_pre_2022.npz>`, empreintes fixées, 1 024 témoins. Feuille dates uniquement, aucune valeur d’indice en entrée du diagnostic, aucun entraînement, réserve fermée.