# WORLD · Les bougies DVOL sont étiquetées au début de la période sur le lot testé

Sur les 49 bougies horaires épinglées du **1er avril 00:00 UTC au 3 avril 00:00 UTC inclus**, la [source Deribit](https://docs.deribit.com/api-reference/market-data/public-get_volatility_index_data) livre aussi 5 bougies de 12 h et 3 de 1 jour, sans trou ni doublon. Une étiquette à la borne supérieure est renvoyée, même si les heures suivantes ne font pas partie du paquet horaire.

| Convention testée | OHLC 12 heures identiques | OHLC 1 jour identiques |
|---|---:|---:|
| Étiquette à la première heure du bloc | **4 / 4** | **2 / 2** |
| À la dernière heure du bloc | 0 / 4 | 0 / 2 |
| À la coupure de fin du bloc | 0 / 4 | 0 / 2 |

Les seules clôtures donnent les mêmes comptes, à tolérance absolue 1e-8. Il faut donc **décaler l’éligibilité au minimum de la pleine durée de la bougie**, et non lire son cours de clôture à l’horodatage d’ouverture. C’est une inférence à partir de la cohérence interne de trois exports sur deux jours : ne pas généraliser à toutes les dates sans vérifier ailleurs, ni traiter clôture de la période comme heure attestée de première diffusion. Pour l’horizon prévisionnel, un futur pilote devra comparer un délai conservateur et un retard supplémentaire, sans présumer une arrivée immédiate. Le masque initial du 1er avril reste en place. Cache local des prix non redistribué ; aucun modèle, aucun score ni donnée de réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) (`python check.py dossier_local_non_public`) · [Empreintes et comptes](results.json).
