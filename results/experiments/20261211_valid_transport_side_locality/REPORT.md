# VALID — Quels choix change le sens du conflit ?

Deux relectures des prédictions gelées et reconstruction des frontières, au seuil de probabilité historique propre à chaque origine. Aucune cible réservée ni nouvel ajustement.

Contre le champ masqué global, le sens change **8 décisions horaires (4 réparées, 4 nouvelles erreurs)** et **14 décisions quotidiennes (8 réparées, 6 nouvelles erreurs)**, toutes aux clôtures. Le champ masqué et l’ancien déplacement donnent le même tableau. Le léger avantage brut à J+1 vient donc de deux bonnes décisions nettes, pas d’une amélioration étendue à la cohorte.

Contre CUT/TWIN, le candidat global n’agit pas seulement sur les clôtures : il fait 113 changements horaires hors clôture (54 réparations, 59 nouvelles erreurs) et 53 changements quotidiens (19/34). L’amélioration à J+1 sur les clôtures (47/36) ne compense pas la perte hors clôture. Les décomptes nets ne sont pas la précision équilibrée ; ils localisent les erreurs. Aucun gain robuste ni nouveau canon.

Reproduction avec les sorties privées des deux exécutions : `PYTHONPATH=. python research/trame_parallel/valid_transport_side_locality.py a` puis `b`.
