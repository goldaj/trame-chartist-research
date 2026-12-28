# Transfert à H+1 : horloge du mot antérieur

Protocole `884ccacdea67ff3d4606226f2b5e60e156ed7e3c`, aucun nouveau réglage par rapport au lot J+1. 26 244 fixtures, 209 952 vérifications de préfixe, 2 995 événements de durées exactement retardées sur les trois segments contigus. 16 fichiers natifs SHA-256, 8749 TRAIN 2018 et deux fenêtres DEV 1453 heures chacune. Réinitialisation à toute rupture. 18 évaluations. Pas de réserve ni de nouvel accès externe.

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST | Borne delta BA pp |
|---|---:|---:|---:|---:|
| LAST | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| AGE | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| LENGTH | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| EMIT | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| REPEAT | 54.313 | 57.528 | -8 / 7 | -1.079 / 0.033 |
| REVERSE | 55.222 | 56.880 | 3 / -3 | -0.525 / -0.829 |
| FIX4 | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| CLOCK-LAG | 53.766 | 56.704 | -16 / -5 | -2.354 / -1.593 |
| TOKEN-LAG | 54.631 | 57.187 | -4 / 2 | -1.160 / -0.315 |

REPEAT ferme 359/378 mots (348/364 déclenchements) contre REVERSE366/373 (349/354), FIX4 363/363. REPEAT et CLOCK-LAG ont des états différents sur 931/946 heures, CLOCK-LAG et TOKEN-LAG 805/821. Malgré ces divergences, AGE, LENGTH, EMIT, FIX4 reproduisent chaque décision LAST. REPEAT améliore LAST en seconde fenêtre de 0,468 pp (+7 bonnes réponses nettes, borne descriptive +0,033 pp), mais perd 8 bonnes réponses en première. Vers CLOCK-LAG +8/+12 nettes mais bornes −0,736/−0,400 pp. Donc pas de transport du gain J+1 sur le témoin retardé. Les dates ont été explorées et les bornes ne constituent pas une confirmation indépendante. Pas de comparaison CUT appariée, pas de promotion. Les noms techniques historiques ANY_MAX/ANY_CLOCK et vsMAX désignent ici REPEAT/REVERSE et REPEAT/CLOCK. Sources Bitstamp historiques déjà disponibles pour recherche non commerciale, aucune redistribution de prix, poids, prévisions par cas.

Rejouer `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code.