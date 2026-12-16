# VALID — J+1 : en 2021, sept bascules ne suffisent pas, même avec les réponses

| Même menu et mêmes origines | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Routeur causal observé | 58,048 % | 54,280 % |
| Décisions effectivement changées | 41 | 7 |
| Réparations rétrospectivement accessibles | 61 | 37 |
| Plafond aux mêmes nombres de bascules, parfaitement choisies | 69,792 % | **57,664 %** |
| Nombre minimal de bascules toutes correctes pour 60 % | 11 | **16** |
| Plafond sans budget, avec réponses | 74,531 % | 65,712 % |

**En 2021, mieux choisir les sept bascules ne peut donc pas suffire.** Les agrégats identifient univoquement **une hausse réparée et six non-hausses dégradées**. Le manque de réparations coûte 9,747 points par rapport au plafond total, et les dégradations 1,685 point de plus. En 2020, un meilleur choix est possible à volume constant seulement au sens de l'oracle : l'écart de 16,484 points au plafond se divise entre 10,868–11,981 points de réparations non prises, 4,502–5,615 points de dégradations. Les extrémités sont liées et ne s'additionnent pas librement.

Calcul sur les mêmes deux experts, sans étiquette individuelle ni fit : [couverture agrégée](../20261216_valid_j1_volume_extrema_overlap/metrics.json) et [routeur agrégé](../20261216_valid_j1_expert_feedback_sign_router/metrics.json). Reconstruction des deux dénominateurs par année sous tolérance de 1e-8 point ; les découpages 2020 sont compatibles avec les marges publiées, pas nécessairement tous réalisables avec l'ensemble des journaux non publiés. Plafond calculé en prenant les gains pondérés les plus forts parmi les réparations effectivement offertes, pas en forgeant d'expert opposé. Ce n'est pas une invitation à forcer plus de bascules : le problème suivant consiste à reconnaître des occasions supplémentaires causalement, sans augmenter les erreurs. Aucun 60 % prédit. Réserve fermée.

Rejouer : `node check.mjs overlap-metrics.json router-metrics.json`.