# Une grille horaire du mempool ne donne pas une file fraîche au changement d’heure

Sur trois journées de contrôle (3 janvier 2017, 2019 et 2021), le [service historique Jochen Hoenicke](https://jochen-hoenicke.de/queue/) répond avec 24 observations à la requête i=60. Avec disponibilité fixée à l’horodatage plus 60 secondes, **0/72** origines ont une observation de moins de 15 minutes, mais **72/72** en ont une de moins d’une heure (âge max 3 599 s).

Le mode horaire ne peut donc pas servir de substitut à une clôture minute dans ce pilote. Deux options à opposer explicitement : signal retardé volontaire à une heure et prélèvement plus fin avant chaque origine. Il faut contrôler la phase et la densité sur d’autres jours avant tout entraînement. Pas de score BTC, aucun accès à la réserve.
