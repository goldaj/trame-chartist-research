# H1 · Le vote quotidien ne corrige pas le repère horaire

Sur **8 760 heures** de 2021, utiliser le signe de TWIN dans les désaccords donne **53,467 %** contre **53,807 %** pour CUT (205 erreurs réparées, 235 créées). La version sans porte choisit le même coefficient +0,01 et donne les mêmes décisions : ajouter un vote de même signe à CUT ne le fait pas changer de côté. Le témoin quotidien retardé choisit zéro, garde CUT et évite ces dégâts. L’intervalle du candidat [−0,732 ; +0,068] point inclut zéro.

La porte s’ouvre sur **4 489** des 8 738 origines ayant deux éditions quotidiennes consécutives. Aux autres heures CUT reste inchangé. Le témoin « −CUT seulement en désaccord » est vérifié identique au signe quotidien sur ce sous-ensemble ; ce n’est pas un quatrième modèle. Cinq perturbations de sorties non encore disponibles ne changent aucun vote passé. Le rapprochement utilise la date d’origine prévue plus une heure de marge, pas la date de la cible ni une réception attestée.

Pas de réserve ni de redistribution des prévisions. `OPENBLAS_NUM_THREADS=1 python run.py CUT.npz TWIN.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).