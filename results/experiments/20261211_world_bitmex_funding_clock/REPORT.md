# Horloges BitMEX : annonce ≠ paiement

Avec la base Kraken limitée aux fenêtres 2021 vérifiées, sondage d'une autre famille de données : **financement XBTUSD**, pas un substitut à l'écart future–spot. [Documentation BitMEX](https://www.bitmex.com/blog/xbtusd-funding-mean-reversion-strategy) : dans le régime décrit en 2017, le taux annoncé peut être connu huit heures avant d'être débité. [Changement de méthode d'avril 2017](https://www.bitmex.com/blog/bitcoin-usd-swap-funding-rate-calculation-changes) : ne pas traiter le niveau brut comme une série homogène autour de cette date.

Sonde bornée à six semaines disjointes 2017–21: [historique officiel](https://docs.bitmex.com/api-explorer/get-funding), **6 réponses 403 depuis cet environnement**, aucun taux récupéré. Le code se relance sans dépendance par `python check.py`. Les deux fichiers gratuits de ticker annoncés par [Tardis](https://docs.tardis.dev/historical-data-details/bitmex), 1er juin 2019 et 1er novembre 2021, redirigent hors de l'URL demandée : non retenus ici faute de qualification de destination. Ce n'est pas une preuve d'absence de données.

Ne pas antidater un taux de huit heures sur ces seules pièces. Exiger une archive de réception et établir la relation avec la date de débit ; garder séparés niveau, changement de régime, et âge de l'annonce. Pas de fit ni de prédiction, réserve intacte.
