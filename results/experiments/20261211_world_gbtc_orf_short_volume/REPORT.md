# Flux GBTC OTC : source FINRA identifiée, archives non récupérées

Indicateur distinct de la décote ou des prix : part des volumes de ventes à découvert **rapportés** sur GBTC en heures régulières dans le fichier ORF. Le [guide FINRA](https://www.finra.org/sites/default/files/2020-12/short-sale-volume-user-guide.pdf) documente date, symbole, volume short et volume total. La [notice de juin 2021](https://www.finra.org/sites/default/files/2021-06/Regulatory-Notice-21-19.pdf) distingue explicitement ce flux agrégé de l'encours des positions vendeuses. Un ratio élevé n'est donc pas une mesure de positions nettes.

Sonde directe du CDN FINRA sur sept dates 2019–2021, à la route ORF `FORFshvol` : **sept HTTP 403**, aucune ligne récupérée. Ce résultat ne démontre ni l'absence de GBTC dans l'archive ni l'absence de ventes. Source alternative : filtre date, symbole et ORF dans la vue officielle ou accès en lecture autorisé via le [catalogue](https://developer.finra.org/catalog). Ne pas substituer le jeu de démonstration ni contourner les refus. La [notice de lancement](https://www.finra.org/sites/default/files/NoticeDocument/p120044.pdf) décrit une publication après clôture, sans donner une heure exacte pour les dates sondées.

`python audit.py` reproduit le test direct. Aucun accès de compte, donnée de réserve, score ou mise en production.
