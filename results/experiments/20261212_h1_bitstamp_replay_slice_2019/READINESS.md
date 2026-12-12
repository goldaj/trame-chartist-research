# H1 — La seconde voie publique de réception ne répond pas encore

L’API de [rejeu historique officielle](https://docs.tardis.dev/api/http-api-reference) permet le lot préfixé de cinq minutes sans clé. Tentative d’ouverture du lot 01/07/2019 à 00:30 UTC : erreur de connexion sans réponse HTTP, **aucun octet reçu**, pas de deuxième essai dans ce cycle. Les compteurs du script ne sont pas des mesures obtenues sur ce lot.

La capture locale déjà vérifiée à 00:00 sur la même date reste disponible : [comparaison à onze coupures](../20261212_valid_bitstamp_clock_seconds_scan/REPORT.md), six écarts d’horloge sur une seule minute, insuffisant pour tester l’alignement de Zenodo. Arrêter les relectures de cette seule minute comme si elles étendaient l’échantillon. La meilleure voie est de récupérer un nouveau segment officiel ou de compléter le flux Zenodo avant comparaison. Aucun compte, frais ou score. `PYTHONPATH=. python check.py`, [protocole](PROTOCOL.md).
