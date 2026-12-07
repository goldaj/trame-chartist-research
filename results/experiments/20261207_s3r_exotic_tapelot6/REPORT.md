# H1-319 TAPELOT6 : une date TRAIN et une date MONITOR de plus

[Protocole](../../../research/s3r_exotic/PROTOCOL_319_TAPELOT6.md), `9585f3a072dd0f297e80a552bd742251bf7c2ac7` ; 3 octobre 2019, puis 10 janvier du calendrier figé. Quatre requêtes officielles et 9,53 MiB de ZIP transférés, empreintes vérifiées. 48/48 heures concordent avec la bougie sur les neuf champs ; 2 880 minutes présentes. Les signes de rafale stricte diffèrent du flux net sur 16/48 heures ; trois changent si on assouplit les égalités.

Au total **16 journées** de source vérifiées, 384 heures ; **13 dates** sont dans le sous-échantillon fixé, soit au plus 207 origines TRAIN et 92 MONITOR sous marge. Les six lots consomment 46,40 MiB de ZIP ; faire le bilan de 48 MiB avant un nouveau lot entier. Besoin théorique restant : 23 jours TRAIN et six MONITOR. Aucun fit ni label MONITOR utilisé.

`python -m research.s3r_exotic.tapelot6_h1_319 --out exotic319` ; deux replays identiques et aucun prix, événement ou étiquette de direction publié ; réserves intactes.
