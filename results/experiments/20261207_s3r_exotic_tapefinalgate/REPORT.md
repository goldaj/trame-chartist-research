# H1-353 TAPEFINALGATE — un seul échec TRAIN encore tolérable

[Protocole](../../../research/s3r_exotic/PROTOCOL_353_TAPEFINALGATE.md) · [Code](../../../research/s3r_exotic/tapefinalgate_h1_353.py) · [Mesures](metrics.json)

**155,38 MiB** chargés, 36,62 restants. 28 TRAIN et 9 MONITOR, au plus 644 et 207 origines. Il faut encore qualifier **4 des 5** dates TRAIN restantes et **1 des 4** MONITOR. Une archive incomplète et cinq refus de taille restent hors seuil. Les cinq dates utiles coûteraient ~21,58 MiB au coût moyen observé, 24,01 à la médiane, 30,82 au p90 et 40 au plafond. Projection conditionnelle, aucune garantie de succès.

Prochaines dates dans l’ordre fixe : 22 août puis 26 septembre, deux TRAIN, puis 24 octobre. Pas de relèvement ni de réessai. Revue avant une borne de lot franchissant 176 et arrêt si impossible, sans dépasser 192 MiB. Vérifier la marge du calendrier et la taille après chaque lot et avant nouvelle date. Aucun réseau ni modèle dans cet audit ; deux sorties identiques.
