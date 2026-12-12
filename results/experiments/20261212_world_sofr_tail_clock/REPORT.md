# Monde : la dispersion SOFR varie même quand la médiane se fige
62 dates effectives communes au T4 2021 dans l'[API primaire NY Fed](https://markets.newyorkfed.org/static/docs/markets-api.html). Montants/percentiles monotones et volumes positifs ; zéro marque de révision dans les trois réponses modernes. Les champs du test sont les taux pondérés par volume ; mesures en points de base.

| Série | États différents de la médiane | Queue p99 − médiane (min/med/max) | Écart p75 − p25 (min/med/max) | Queue bouge sans médiane |
|---|---:|---:|---:|---:|
| SOFR | 3 | 8/10/12 | 1/2/5 | 5 transitions |
| BGCR | 1 | 10/10/10 | 0/0/0 | 0 |
| TGCR | 1 | 10/10/10 | 0/0/0 | 0 |

Les trois mesures sont identiques entre TGCR et BGCR sur 62/62 dates, malgré des volumes différents. En revanche SOFR et BGCR diffèrent 9 fois sur la queue et 62/62 fois sur l'écart interquartile. Ne pas traiter des marchés emboîtés comme trois observations indépendantes. La queue de SOFR offre une information descriptive distincte de la médiane dans ce lot ; son pouvoir directionnel n'est pas mesuré.

[Horloge officielle NY Fed](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) : lendemain ouvré pour le taux quotidien SOFR ; annonce habituellement autour de 8 h heure de New York, révision possible le jour même vers 14 h 30. La page actuelle ne remplace ni calendrier d'époque ni journal d'arrivée. La chaîne vide de révision de l'archive moderne n'est pas une copie horodatée du premier tirage. Ne pas joindre date effective ou publication supposée pour une étude d'annonce ; prochains prérequis, qualifier les calendriers et appliquer une garde au-delà des révisions pour un test exploratoire. La date effective du 31 décembre ne constitue pas un signal disponible en 2021. Aucun BTC ni réserve.

Rejeu `python check.py DOSSIER_JSON`, via `/api/rates/secured/{sofr,bgcr,tgcr}/search.json` avec `startDate=10/01/2021&endDate=12/31/2021&sort=postDt:1`. Une première requête SOFR expirée, une relance bornée réussie. Trois empreintes dans le code.
