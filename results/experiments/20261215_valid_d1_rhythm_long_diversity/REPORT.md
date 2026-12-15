# VALID · Le rythme entraîné plus longtemps ne découvre aucune correction inédite

Sur **365 dates de 2021**, TWIN **55,698 %**. Les deux fenêtres courtes réparent respectivement **1** et **9** erreurs distinctes. La fenêtre cumulée répare **5** erreurs, toutes déjà réparées par la fenêtre courte récente. Elle change moins de décisions (**13** au lieu de **26**) et introduit moins de nouvelles erreurs (**8** au lieu de **17**). Son score monte, mais elle ne couvre pas d’erreur supplémentaire ; le témoin exact à nombre de bascules fixé couvre forcément au moins zéro nouveau cas.

Avec les réponses connues, deux ou trois fenêtres donnent le même plafond local **58,398 %**. Il manque encore au moins **6** réparations parfaites pour 60 % sur ce menu (borne optimiste sur la classe la plus pondérée). Sans connaître les réponses, suivre n’importe quel désaccord donne **53,464 %** ; exiger au moins deux fenêtres donne **54,868 %**, toujours en dessous de TWIN. Ce n’est ni le plafond de tous les modèles ni un gain confirmatoire.

[Rejeu source et cohortes](../20261215_d1_m1_rhythm_long_train/REPORT.md). Depuis le checkout TRAME avec PYTHONPATH=. : `python check.py <pilote D1 historique long.py> <pilote H1 rythme.py>`. Aucun résultat individuel ni réserve.
