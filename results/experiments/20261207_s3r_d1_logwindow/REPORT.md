# D1-286 LOGWINDOW — accès historique à une fenêtre de logs USDC

[Protocole](../../../research/s3r_d1/PROTOCOL_286_LOGWINDOW.md) · [Code](../../../research/token_grammar/logwindow_d1.py) · [Mesures](metrics.json)

Le premier appel, filtre source zéro, sur les blocs 9 000 000 à 9 001 023 via l'[API de logs documentée](https://docs.blockscout.com/devs/apis/rpc/logs), renvoie **HTTP 403** (17 octets). Arrêt au premier refus selon le protocole ; le filtre destination n'a pas été envoyé. Ce résultat ne dit rien sur la présence d'événements ni la couverture de Blockscout en général. Pas de nouvelle tentative, de clé ni de changement de route pour ce test. L'accès historique sans frais n'est pas établi pour cette route ; ne pas intégrer de série à partir de ce résultat.

La relecture locale de la capture produit les mêmes agrégats. Aucun prix, modèle, label réservé ou ordre. Pour vérifier une capture existante : `python -m research.token_grammar.logwindow_d1 --private <capture> --out <rejeu>/metrics.json --replay`.
