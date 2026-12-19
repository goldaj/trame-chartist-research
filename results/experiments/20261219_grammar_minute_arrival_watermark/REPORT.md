# Ordre des reçus : le premier arrivé n'est pas le premier seuil touché

Sur 48 cas synthétiques exhaustifs, l'émission définitive au premier reçu inverse le sens dans **8 cas**. Attendre d'avoir reçu toutes les minutes antérieures nécessaires retrouve le premier contact chronologique dans **48/48** cas. Le délai logique supplémentaire est exactement zéro dans ce scénario discret : avec un retard borné à une minute, les deux reçus peuvent être inversés lorsque leur heure de réception est à égalité. Cela **ne** garantit pas une latence nulle en production ou avec un retard plus long.

Le test séparé d'une minute manquante ne produit aucune émission définitive par préfixe, alors que le premier reçu propose le signe opposé à celui du chemin complet de la fixture. Une heure de réception n'autorise donc pas à supposer qu'un trou est neutre. Maintenir un état « incomplet » jusqu'à réception ou jusqu'à une règle documentée de clôture sans confirmation.

[Protocole](PROTOCOL.md) · [Code V8](check.js) · [Agrégats](aggregate.json). Deux exécutions identiques. Ce résultat valide une règle de lecture des événements, pas les horaires du fichier historique Bitstamp ni la direction du BTC. Aucun score de marché ; réserve fermée.
