# GRAM · Parité des segmentations concurrentes

Sur 32 766 mots artificiels, 3 446 présentent une ambiguïté et 820 atteignent la frontière stricte. `010100010` et `010101000` ont mêmes longueur, bords, histogramme, première ambiguïté (5) et multiplicité finale (0). Pourtant seul le second passe de 2 à 3 partitions en position 7. Le découpage utilise l’évolution du nombre de lectures possibles, pas uniquement leur présence. Les traces DP coïncident avec l’énumération indépendante et sont invariantes à l’échange des symboles et à l’ajout d’un suffixe.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_parse_parity.js) · [Métriques](metrics.json). Deux exécutions identiques. Une application devrait distinguer les silences de données manquantes, compter la durée, et comparer à la seule alternance, au premier préfixe ambigu et à un masque de même couverture. Aucun signal BTC mesuré.
