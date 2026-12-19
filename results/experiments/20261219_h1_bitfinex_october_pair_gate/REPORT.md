# Bitfinex minute : pilote borné arrêté au délai de connexion

Aucun fichier n'a été reçu sur la [requête publique de bougies](https://docs.bitfinex.com/reference/rest-public-candles) d'une minute, pour BTC/USD du 1 au 2 octobre 2018 : curl 28, connexion expirée à 12 s. La requête horaire n'a pas été lancée après l'échec. Pas d'empreinte, de comparaison d'étiquettes ou de résultat entre places ; ce timeout ne démontre ni l'absence ni une divergence de données.

Bornes exactes de la requête : route `/v2/candles/trade:1m:tBTCUSD/hist`, `start=1538352000000&end=1538524799999&sort=1&limit=2880`. [Protocole](PROTOCOL.md) · [Contrôle préparé, non exécuté](gate.py). Ne pas relancer en boucle ni remplacer la cible Bitstamp. Cohorte minute native inchangée, pas de nouveau score et réserve fermée.
