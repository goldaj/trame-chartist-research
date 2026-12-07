# D1-232 PHRASEBOOK : huit prototypes changent peu le lexique quotidien

[Protocole](../../../research/s3r_d1/PROTOCOL_232_PHRASEBOOK.md) gelé à `b4b1683ee7b6b6673ab577eaa6cee3d8bd534779` ; huit distances à des courbes types apprises sur TRAIN par itérations de Lloyd. Aucun prototype n’utilise le pli de test. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **54,639 %**, contre **54,521 %** pour TWIN, **54,529 %** pour prototypes avec rotations variables et **53,139 %** pour huit retours bruts de 3 h. Seulement quatre décisions changées pour le candidat ; IC95 % apparié vs TWIN [−0,089 ; +0,346] point, deux années sur cinq gagnées. Le Brier est légèrement pire (0,247741 vs 0,247736). Les prototypes battent le témoin brut, mais la faible masse de désaccords (0,220 point) et la rotation non battue excluent un gain qualifié.

`python -m research.s3r_d1.phrasebook_d1_232 --out daily232` ; deux replays CPU identiques. Fixtures d’échelle et absence d’effet des observations TEST sur les prototypes. Aucun vecteur individuel publié ni réserve ouverte.
