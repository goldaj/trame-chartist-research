# D1-1016 — Désaccord Kendall

Port exact de H1-1116. Contrôle UTC passé, y compris les deux dates de bascule d’heure ; deux rejeux concordants. Sur 1 826 origines, 12 fermetures robustes (0,66 %) contre 121 faibles. Les 12 ont toutes une marge minimale de 1. L’ajustement porte sur 1 441 lignes TRAIN valides via le contexte partagé, mais seules 11 fenêtres y déclenchent le motif (5 TRAIN court, 14 en remontant à 2012, comptage des fenêtres complètes). Ce résultat n’est pas une estimation isolée de l’efficacité des déclenchements.

BA principale 54,198 % ; durée 54,190 % ; inversion faible 53,792 % ; TWIN 54,521 %. Écart vs TWIN −0,322 pp, IC bloc 95 % [−1,360 ; +0,718]. Brier 0,247785 vs 0,247736. TRAIN court 54,037 %, avec 2012 : 54,097 %. Aucun gain robuste ni sélection. Corpus 2022–26 fermé.
