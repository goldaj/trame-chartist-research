# Inversions : ce qu’un horodatage grossier peut certifier

Sur 3 136 paires de chemins synthétiques, 840 ont une inversion au temps fin, 360 en phase 0, 590 en phase 1. Les deux phases perdent 58 cas ; elles certifient toutes deux 168 cas mais se contredisent en sens sur 6. Le premier sens fin est inversé 8 fois en phase 0 et 4 en phase 1.

Une transformation d’horloge monotone peut remplacer une comparaison stricte par une égalité, mais ne peut pas inverser son signe. Deux rangs de signes contraires dont le signe subsiste prouvent donc qu’il y a eu une inversion fine au plus tard dans le bac du second rang. Ils ne prouvent ni le premier sens ni l’heure du premier événement : A=(0,4,5), B=(1,2,6) donne +,−,+, mais les bacs de phase 0 donnent 0,−,+. La certification ne concerne que l’appariement et les flux identiques, pas la transposition entre places ni les bougies OHLC.

[Code](gram_quantum_inversion_coarsening.py) · [Mesures](metrics.json) · [Protocole](PROTOCOL.md). Aucun test de prévision, réserve fermée.