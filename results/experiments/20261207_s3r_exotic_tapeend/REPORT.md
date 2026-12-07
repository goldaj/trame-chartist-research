# H1-355 TAPEEND — dernière revue de couverture avant le plafond

[Protocole](../../../research/s3r_exotic/PROTOCOL_355_TAPEEND.md) · [Code](../../../research/s3r_exotic/tapeend_h1_355.py) · [Mesures](metrics.json)

**168,39 MiB** chargés, 23,61 restants. 30 dates TRAIN et 9 MONITOR, au plus 690 et 207 origines. Il faut encore qualifier **2/3 TRAIN et 1/4 MONITOR**. Le minimum de trois jours réussis coûterait 13,29 MiB à la moyenne, 14,46 à la médiane, 18,53 au p90 et 24 au plafond. Ni projection ni budget ne garantissent que les dates nécessaires arrivent avant épuisement : l’ordre fixé comprend d’autres MONITOR avant les derniers TRAIN.

Prochaine date dans l’ordre : 24 octobre 2019, pire total 176,39. Un fichier à la fois, revue de la marge à chaque acquisition et jamais de requête si la borne de 8 MiB ne tient plus sous 192. Arrêter lorsque la couverture est suffisante ou infaisable, conserver les refus, aucune hausse ni substitution. Deux lectures identiques, aucun réseau ni cible ou modèle ici.
