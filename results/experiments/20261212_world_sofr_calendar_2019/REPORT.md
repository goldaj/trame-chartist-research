# Monde : archives SOFR 2019, une ligne n'a pas de distribution
250 dates effectives, exactement les séances ouvertes du [calendrier SIFMA publié avant 2019](https://www.sifma.org/wp-content/uploads/2018/12/2019-Outlook-FINAL.pdf#page=46). Six clôtures anticipées présentes. Le lendemain de semaine naïf serait trop tôt sur 11 éditions, jusqu'à trois jours. Minuit UTC après la fenêtre de révision annoncée est une garde exploratoire, pas un horodatage de première diffusion. L'édition effective du 31 décembre est à n'utiliser qu'en janvier 2020.

**31 mai :** le SOFR médian et le volume existent, mais les quatre percentiles sont littéralement `NA` dans le JSON. La première lecture les a correctement refusés comme valeurs numériques. Le programme conserve la médiane, mais écarte les deux transitions adjacentes aux quantiles manquants sans pont. Zéro indicateur de révision non vide ne rend pas les quantiles présents et ne prouve pas l'archive du premier tirage.

| Trimestre d'arrivée de la transition | Paires totales / quantiles complets | Médiane bouge | p99−médiane bouge | IQR bouge | Queue bouge sans médiane |
|---|---:|---:|---:|---:|---:|
| T1 | 60/60 | 49 | 51 | 31 | 8 |
| T2 | 63/61 | 48 | 40 | 34 | 7 |
| T3 | 64/64 | 57 | 54 | 37 | 4 |
| T4 | 62/62 | 49 | 43 | 37 | 7 |

Que la queue distingue 26 transitions stables de médiane fournit un mécanisme d'observation, pas un résultat prédictif. Aucun BTC ni réserve. Origine : [API officielle NY Fed](https://markets.newyorkfed.org/static/docs/markets-api.html), `/api/rates/secured/sofr/search.json?startDate=01/01/2019&endDate=12/31/2019&sort=postDt:1`. Rejeu `python check.py sofr.json` avec SHA-256 épinglé.
