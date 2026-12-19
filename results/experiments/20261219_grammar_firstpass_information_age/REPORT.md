# Un premier passage peut être connu avant la fin de l’heure
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Agrégats](aggregate.json). Nombre de directions certaines dans les **1 458 heures Binance** selon le délai depuis l’ouverture, uniquement après clôture de la sous-bougie utile et à seuil ±20 pb :

| Résolution | À 15 min | À 30 min | À 45 min | À 60 min |
|---|---:|---:|---:|---:|
| 1 min | 899 | 1136 | 1260 | 1319 |
| 5 min | 863 | 1099 | 1223 | 1282 |
| 30 min | 0 | 883 | 883 | 1060 |
| 60 min | 0 | 0 | 0 | 895 |

À la minute, **899/1 458 (61,66 %)** sont déterminées dès 15 min et **1 136/1 458 (77,91 %)** à 30 min. Médiane parmi les directions identifiées : 7 et 9 minutes sur les deux mois (10 min aux deux mois avec des bougies de 5 min). Les 137 heures sans passage ne sont attestées qu'à la fin. Deux premières touches restent indécidables à la minute ; continuer l'heure ne résout pas la chronologie de cette minute.

Sur la seule journée native Bitstamp, 10/24 directions sont déterminées à 15 min et 21/24 à 60 min ; ce n'est pas une fréquence généralisable. Les contrôles de suffixe et l'égalité avec le décodeur de l'heure fermée passent. Cela fixe une **borne de disponibilité du contenu**, pas le reçu des bougies, la valeur du token encore ouvert ou une amélioration de la prévision. Deux sorties identiques, aucun score ou réserve.
