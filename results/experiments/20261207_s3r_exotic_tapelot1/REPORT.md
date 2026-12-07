# H1-311 TAPELOT1 : 48 heures supplémentaires, sous le premier plafond

[Protocole](../../../research/s3r_exotic/PROTOCOL_311_TAPELOT1.md), `dd5e32dae150432b26ebc077a62032747497afc3` ; 3 janvier et 7 février 2019, premiers jeudis non disponibles de [TAPECALENDAR](../20261207_s3r_exotic_tapecalendar/REPORT.md). Les quatre requêtes officielles ont transféré 5,35 Mo (5,10 MiB) de ZIP pour deux dates TRAIN ; empreintes vérifiées. 48/48 heures concordent avec les bougies sur les neuf champs et 2 880/2 880 minutes présentes. Les champs de rafale stricte sont calculables sur toutes les heures des deux journées ; le signe diffère du flux net sur 16/48 heures, quatre signes changent si on assouplit le traitement des égalités.

Au total **7 jours qualifiés en source**, 168 heures de flux ; **4 jours** sont dans le calendrier du pilote (69 origines TRAIN et 23 MONITOR au plus après marge). Les dates hors calendrier ne sont pas ajoutées au fit. La première étape consomme 5,10 MiB de ZIP du plafond de 192 MiB, bilan d'étape à 48 MiB. Pas de fit avant couverture et preuves de cohorte ; pas de changement de calendrier si blocage.

`python -m research.s3r_exotic.tapelot1_h1_311 --out exotic311` ; deux replays identiques sur fichiers d'origine et manifests. Aucun prix ni événement publié ; réserves intactes.
