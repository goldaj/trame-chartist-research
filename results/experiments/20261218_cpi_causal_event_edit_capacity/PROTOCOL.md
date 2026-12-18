# Protocole gelé : capacité de correction autour des annonces CPI/salaires BLS

Question : combien d’erreurs des références BTC pourrait corriger *au maximum* un outil limité à la suite immédiate d’une annonce macro ? Ceci est un diagnostic avec oracle parfait, pas un score prédictif.

- Fenêtre fixe : 2021 UTC uniquement, hors réserve. Prendre les origines et classes de CUT (horaire) et TWIN (quotidien) disponibles dans leurs artefacts de monitoring, filtrées sur cette année sans réentraînement et sans exclusion des autres origines.
- Les douze dates nominales et leur première heure admissible viennent du [calendrier BLS audité](../../../research/macro/20261218_cpi_earnings_calendar_2021.md) : heures H+1 premier créneau après embargo, J+1 lendemain 0 h UTC. Un calendrier ne prouve pas qu’un paquet est reçu.
- Masques H+1 : premières 1, 3, 6, 24 origines horaires à compter du premier créneau. Masque J+1 : uniquement la première origine admissible. Contrôles additionnels distincts, mêmes heures UTC et jours de semaine mais chaque événement décalé de −7 jours ou +7 jours ; aucune origine hors 2021. Union et déduplication des masques.
- Pour chaque masque, corriger hypothétiquement chaque erreur de référence et ne modifier aucune bonne décision. Rapporter origines totales, vrai/faux positifs mutés, taux de couverture, équilibrage du score par classe sur **toute** l’année. Comparer à 60 % uniquement comme plafond de ce masque, sans classement de prédicteurs, p-valeur ni sélection à partir des placebos.
- Exécuter sur Dot Cloud hors réseau si possible, sur les artefacts privés historisés ; ne publier ni prix, ni prédictions par observation ni labels. Publier code, hash des entrées et agrégats. Rien n’est chargé au-delà du 31 décembre 2021.
