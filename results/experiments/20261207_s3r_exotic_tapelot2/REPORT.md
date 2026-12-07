# H1-313 TAPELOT2 : deux dates TRAIN supplémentaires

[Protocole](../../../research/s3r_exotic/PROTOCOL_313_TAPELOT2.md), `50c7e391ad59e60fa6ed242ae253ea9c581ecb51` ; 7 mars et 2 mai 2019, prochains jeudis de [TAPECALENDAR](../20261207_s3r_exotic_tapecalendar/REPORT.md). Quatre requêtes officielles, 5,62 Mo de ZIP (5,36 MiB), empreintes vérifiées. 48/48 heures concordent avec les bougies sur les neuf champs, 2 880 minutes présentes. Les signes de rafale stricte diffèrent du flux net sur 11/48 heures ; trois changent si on assouplit le traitement des égalités.

Au total **9 jours qualifiés en source**, 216 heures de flux ; **6 jours** sont dans le sous-échantillon fixé, soit au plus 115 origines TRAIN et 23 MONITOR après marge. Les deux premiers lots consomment 10,46 MiB de ZIP du plafond de 192 MiB, bilan d'étape à 48 MiB. Pas de fit avant couverture et preuves de cohorte.

`python -m research.s3r_exotic.tapelot2_h1_313 --out exotic313` ; deux replays identiques. Aucun événement ou prix publié ; réserves intactes.
