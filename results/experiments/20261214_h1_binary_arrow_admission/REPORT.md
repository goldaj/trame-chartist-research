# H1 — motif orienté : budget trop faible avant tout entraînement

Sur **8 757 origines** appariées en 2021, avec la dernière bougie close au moins une heure avant t, la règle atteint **481 heures M1** et **113 heures M5**. Trois heures se recoupent, soit **591** dans l'union. **263** erreurs CUT sont accessibles au total. Même en les corrigeant toutes sans créer de dommage, le plafond est **56,823 % local**, ou **56,317 % sur les 43 800 origines** avec CUT ailleurs (référence **55,714 %**).

À heure, mois et signe CUT appariés, le gain oracle local de l'union (+3,008 points) est inférieur au placebo médian (+3,118). M5 seul est un peu au-dessus de son placebo médian (+0,690 contre +0,607), dans sa bande descriptive à 95 % et sur 113 heures seulement. La rareté, pas seulement la qualité du décodage, exclut ici un test sérieux des 60 %. **Pas de fit** sur ce masque, pas de retouche du seuil au vu des labels.

Reproduction : `python h1_binary_arrow_admission.py <CSV Bitstamp> <sorties gelées de CUT>` avec les modules de la [qualification](../20261214_valid_binary_arrow_market/REPORT.md). Les plafonds ne sont pas des scores. Aucun prix individuel ni réserve ouverte.
