# H1-310 TAPECALENDAR : 52 jours fixés et un coût à mesurer avant le pilote

[Protocole](../../../research/s3r_exotic/PROTOCOL_310_TAPECALENDAR.md), `8002b0a10938085558010779ff026ffe0e439888` ; calendrier sur la seule année 2019, jeudis pour limiter les variations de calendrier sans prétendre couvrir les autres jours. 39 jours possibles pour TRAIN, 13 pour MONITOR ; séparation d'une semaine autour du pivot octobre, embargo de 20 h. Un délai d’une heure et la coupure de fin donnent au plus 23 origines par jour (897 + 299 au maximum). L’oracle ou l'actualité du marché ne sélectionnent aucune date.

Deux des cinq dates déjà rapprochées entrent dans le calendrier (4 avril et 10 octobre) : au mieux 23 origines TRAIN et 23 MONITOR. Minimum théorique 32 jours TRAIN et dix MONITOR, donc **40 jours valides supplémentaires** ; si l'alignement retire des heures, il en faudra plus. Anciennes dates hors calendrier conservées pour qualifier la source seulement. Aucun téléchargement dans ce cycle.

Le poids moyen des deux ZIP dans le calendrier est 6,00 MiB. Si ce poids s’appliquait à 40 nouvelles dates, il faudrait environ 240 MiB, au-dessus du plafond de 192 MiB. À plafond intact, il faudrait une moyenne au plus 4,80 MiB par date utile, nette des essais incomplets. Ne pas promettre la couverture : collecte par lots de deux, bilan à 48 MiB, arrêt si le coût ou les trous ne permettent pas le pilote ; chercher alors un échantillon de résumés causal vérifiable plutôt que réduire TRAIN pour obtenir un score.

`python -m research.s3r_exotic.tapecalendar_h1_310 --out exotic310` ; deux replays identiques, inventaire et dates dans metrics. Aucun fit, prix ou événement publié ; réserves intactes.
