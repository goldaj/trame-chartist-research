# H+1 · L’alternance des volatilités ne change aucun verdict

751 dates Cboe, 18 011 heures admissibles sur 26 279 (2019–21). L’alternance pondérée sur GVZ/VIX/VXTLT laisse la direction strictement inchangée (**55,964 % CUT**), malgré de minuscules mouvements du Brier. L’écart d’âge seul donne **55,974 %** avec borne inférieure −0,049 point. La courbure donne **55,900 %** (35 réparations, 52 nuisances) ; le témoin trois retards **55,600 %** et son ajout d’alternance **55,588 %**. Aucune variante retenue. L’enrichissement des retards modifie les décisions mais pas dans la bonne direction.

Le calcul utilise des changements entre observations jointes ayant des dates adjacentes dans l’union des calendriers (pas nécessairement des jours consécutifs). Minuit NY suivant la date est un proxy, pas un horodatage de réception attesté ; ce contrôle n’établit pas non plus une causalité économique. Rejouer `python run.py VXTLT_CSV VIX_CSV CUT_NPZ GVZ_CSV`. Réserve 2022–26 intacte.
