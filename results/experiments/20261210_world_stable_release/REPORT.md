# WORLD · Le rapport stablecoin n’a pas d’horloge qualifiée sur ce cache

Les **1 094 horodatages USDC** d’achèvement archivés sont postérieurs à la fin de 2021 ; ceux du volet USDT Ethereum sont au contraire antérieurs à cette borne. En exigeant l’achèvement des deux extrémités, le rapport USDC/USDT ne couvre **aucune** fenêtre 1, 7 ou 30 jours, même avec sept jours d’attente. Le volet USDT sur Ethereum seul donne 0 cas au premier minuit suivant, 258 au deuxième et 294 au septième pour chacune des trois longueurs. Ces timestamps décrivent l’archive extraite, pas la première diffusion. Une reconstruction indépendante à partir de sources contemporaines reste possible mais n’est pas validée ici. Pas de jointure BTC.

Rejouer : `PYTHONPATH=. python research/trame_parallel/world_stable_release.py stable_supply_sources`. Deux sorties identiques ; seuls agrégats et SHA publiés.
