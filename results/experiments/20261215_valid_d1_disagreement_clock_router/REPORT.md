# VALID : le routeur des huit désaccords passe 60 % en 2020, et se retourne en 2021

Le routeur peut changer chaque jour. Il choisit une alternative seulement si elle a gagné plus qu’elle n’a perdu sur ses huit derniers désaccords déjà résolus avec TWIN. Il attend au moins deux dates de clôture d’écart entre l’étiquette évaluée et l’étiquette courante ; égalité entre deux alternatives = retour à TWIN. Le code rejoue les recettes gelées qui alimentaient l’[oracle volume et intervalles](../20261215_valid_d1_interval_volume_union/REPORT.md), sans ajustement des experts.

| Année | TWIN | Huit désaccords | Soixante jours | Huit, remis à zéro chaque année | Accord des alternatives |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 51,92 % | 51,89 % | 51,92 % | 52,42 % |
| 2020 | 56,65 % | 60,075 % | 57,53 % | 59,67 % | 59,45 % |
| 2021 | 55,70 % | 52,13 % | 53,26 % | 53,49 % | 55,44 % |

En 2020 la file est prête 366 jours, mais la règle ne commute que **41 fois** : 27 réparations, 14 dégradations. Borne inférieure 95 % par mois **57,07 %**. En 2021, 25 bascules, six réparations et 19 dégradations ; perte de **3,57 points**, IC apparié [−6,48 ; −1,08]. Effacer la mémoire au changement de modèle atténue mais ne corrige pas la perte ; cela enlève aussi le franchissement ponctuel de 60 % en 2020. Le témoin des 60 jours ne s’active que sur 73 jours en 2020 et bascule trois fois : une horloge en événements donne plus de décisions, pas une amélioration répliquée.

Geler la règle et ses paramètres tels quels. Le point 2020 est exploratoire sur **la même année déjà étudiée** que les experts : ni nouveau lot indépendant, ni preuve du seuil. Pas de promotion. Le risque identifié est celui d’un bilan passé qui conserve une indication favorable au moment où les erreurs changent.

[Protocole](PROTOCOL.md), [code gelé](check.py), [métriques](metrics.json), sans sortie individuelle. Rejouer depuis le même dossier d’entrées gelées via `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py PATH_VOLUME PATH_INTERVALS`, avec les deux scripts épinglés dans le [replay précédent](../20261215_valid_d1_interval_volume_union/REPORT.md). Les réserves 2022–26 restent fermées.
