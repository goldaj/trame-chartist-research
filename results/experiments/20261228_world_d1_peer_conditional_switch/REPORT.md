# J+1 · commutation conditionnelle entre grammaires des pairs

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/4ba1fc51820b3655a7d0d2e45e028615f20e30a9/results/experiments/20261228_world_d1_peer_conditional_switch/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

112 évaluations, 16 SHA, 5 526 mots synthétiques, 176 603 contrôles préfixe/réflexion, 1 054 durées décalées exactement et 3 396 exemples de frontières ROUTE/INVERSE distinctes. Quatre cibles, 330/695 TRAIN pour 365/731 DEV. Le vote ROUTE prend le dernier token des trois autres actifs, chaque règle verrouille la frontière jusqu'à fermeture. Les scores sont exactitudes équilibrées (%) et bornes descriptives (points).

| Cible | DEV | LAST | COUNT | ROUTE | Borne vs COUNT | INVERSE | MODE |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 49,443 | -9,035 | 52,933 | 48,549 |
| ETH | 2019 | 56,510 | 53,396 | 55,022 | -2,464 | 54,619 | 56,491 |
| XRP | 2019 | 58,100 | 56,689 | 53,891 | -6,042 | 54,661 | 56,410 |
| LTC | 2019 | 53,709 | 54,332 | 55,008 | -3,018 | 52,890 | 51,862 |
| BTC | 2020–21 | 57,362 | 59,011 | 56,167 | -5,164 | 49,898 | 58,480 |
| ETH | 2020–21 | 55,271 | 55,506 | 54,511 | -3,638 | 53,240 | 56,238 |
| XRP | 2020–21 | 56,684 | 57,029 | 54,178 | -5,168 | 55,228 | 53,134 |
| LTC | 2020–21 | 53,245 | 51,533 | 53,511 | -0,814 | 51,724 | 52,754 |

Pour BTC 2020–21, les pairs ferment 394 tokens ROUTE contre 410 INVERSE, 403 ALT, 353 MED, 490 AREA, 546 FIX4. Le vote diffère d'INVERSE 411 jours et d'ALT 337 jours. ROUTE est supérieur à INVERSE de 6,269 points, borne +2,718, et aux deux règles permanentes avec bornes positives (+0,467 MED, +0,042 AREA). Mais il est inférieur à COUNT de −2,843 points, −24 réponses justes et borne −5,164 ; FIX4 fait aussi mieux. MODE seul fait 58,480 %, soit −5 réponses justes contre COUNT et borne −2,532. La concaténation JOINT ne fait que 51,222 %. Sur 2019, ni ROUTE ni MODE ne bat COUNT.

LTC ROUTE 53,511 vs COUNT 51,533 en 2020–21, +18 réponses justes, borne −0,814, vs LAST 53,245 +3 réponses et borne −2,766. ETH MODE 2019 améliore localement COUNT, mais reste sous LAST, et son gain 2020–21 n'a pas de borne positive. Aucun transfert robuste. Il est donc possible d'améliorer des **témoins de grammaire** en choisissant la règle, mais pas de dépasser le simple repère par cette commutation.

Ne pas retuner. CUT/TWIN descriptifs, vecteurs non appariés. Usage de recherche non commerciale, aucune réserve 2022–26, aucun prix, projection individuelle ni ordre.
