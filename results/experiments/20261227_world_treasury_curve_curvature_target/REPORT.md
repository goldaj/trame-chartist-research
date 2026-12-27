# Courbure de la courbe Treasury — cibles rétrospectives alternatives

Préenregistrement [`a57af144bdd41c186081b8a623aedee42be92e08`](https://github.com/goldaj/trame-chartist-research/commit/a57af144bdd41c186081b8a623aedee42be92e08). 56 ajustements, quatre cibles, deux périodes, 38 XML Treasury hashés (2003–21), 4755 séances communes ; trois origines traversant rupture méthodologique exclues. Champ nominal 7 ans qualifié, fixture de courbe affine/translation PASS, deux exécutions identiques, réserve fermée. Disponibilité effective et millésime historique non certifiés ; aucune jointure BTC.

K = 5*y7 − 3*y5 − 2*y10. C'est l'écart de courbure multiplié par cinq, pas un taux négocié. Une interpolation linéaire selon les maturités donne K=0. Cibles séparées, variation suivante positive de y10 ou K.

| Période | Courbe | Cible | TRAIN | N | Égalités cible | K=0 | LAST | LEVEL-K | DELTA-K | SLOPE | DELTA-SLOPE | BOTH-K | LAG-K |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2018 | NOMINAL | 10Y | 3000 | 1000 | 104 | 0 | 52.989 | 50.000 | 51.736 | 52.989 | 51.171 | 51.736 | 50.000 |
| 2015–2018 | NOMINAL | K | 3000 | 1000 | 172 | 0 | 57.553 | 57.553 | 59.054 | 57.553 | 57.553 | 57.553 | 57.553 |
| 2015–2018 | REAL | 10Y | 3000 | 1000 | 117 | 29 | 49.716 | 50.179 | 50.162 | 49.213 | 49.489 | 50.471 | 49.521 |
| 2015–2018 | REAL | K | 3000 | 1000 | 118 | 29 | 63.722 | 63.488 | 63.564 | 63.413 | 63.722 | 62.914 | 63.722 |
| 2019–2021 | NOMINAL | 10Y | 4000 | 749 | 80 | 2 | 52.686 | 52.958 | 48.842 | 52.686 | 49.160 | 48.842 | 52.841 |
| 2019–2021 | NOMINAL | K | 4000 | 749 | 145 | 2 | 56.439 | 56.106 | 55.905 | 56.439 | 56.439 | 55.571 | 56.439 |
| 2019–2021 | REAL | 10Y | 4000 | 749 | 81 | 60 | 49.546 | 50.998 | 48.156 | 49.877 | 50.210 | 52.691 | 48.671 |
| 2019–2021 | REAL | K | 4000 | 749 | 112 | 60 | 62.175 | 62.175 | 61.998 | 59.704 | 62.175 | 59.920 | 62.175 |

BA en %.

**Le diagnostic inverse est important :** la cible construite de courbure réelle dépasse 60 % en brut avec le témoin LAST (63,722 % 2015–18, 62,175 % 2019–21), tandis que le 10 ans réel lui-même fait 49,716 % et 49,546 %. La courbure nominale obtient 57,553 % puis 56,439 % avec LAST. Aucune grammaire n'améliore LAST de façon confirmée : sur 10Y réel récent, BOTH-K 52,691 %, gain de 3,145 pp mais borne −0,134. DELTA-K sur courbure nominale 2015–18 59,054 % contre 57,553 %, borne −0,375, effet non transporté.

Ce résultat montre qu'une cible définie par une relation courte entre trois maturités peut être descriptivement plus prévisible qu'un niveau financier. Il ne prouve ni disponibilité historique exacte, ni rentabilité, ni une meilleure prévision de BTC. L'interpolation, les arrondis en points de base et la méthodologie de construction des données peuvent créer une réversion dans la courbure ; les données actuelles rétrospectives ne permettent pas d'attribuer l'effet à un mécanisme économique. Le critère strict de 60 % borne inférieure sur réserve intacte n'est pas vérifié ; aucune promotion. Aucun déplacement de la cible d'origine.

Reproduction : `python runner.py XML_NOMINAL XML_REEL`. Source Treasury publique : [rendements nominaux](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve) et [rendements réels](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve). Seuls agrégats et code originaux. 
