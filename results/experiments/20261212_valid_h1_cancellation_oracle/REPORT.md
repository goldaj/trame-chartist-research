# VALID — Contre-mouvement : 112 corrections uniques, mais pas de sélecteur

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu exact des deux scores exigés : CUT **56,282 %** et contre-mouvement **55,712 %** sur **35 040 heures** BTC/USD 2018–21 (17 250 non-hausses et 17 790 hausses). Pour chaque ensemble, l'oracle choisit les seules corrections utiles en voyant les vrais résultats : ces plafonds ne sont pas des scores de prévision.

| Ensemble de décisions qui corrigent CUT | Non-hausses | Hausses | Plafond descriptif de BA |
|---|---:|---:|---:|
| Contexte | 2 | 1 081 | 59,326 % |
| Variation absolue | 196 | 1 381 | 60,731 % |
| Contre-mouvement | 40 | 1 142 | **59,608 %** |
| Contre-mouvement inversé | 35 | 1 053 | 59,343 % |
| Union des trois témoins | 229 | 1 689 | 61,693 % |
| Union des témoins avec le contre-mouvement | 249 | 1 781 | 62,009 % |

Sur les 1 182 corrections de la vraie horloge, 1 070 (**90,52 %**) existaient déjà dans un témoin. Les 112 restantes ajoutent seulement **0,317 point** à leur plafond. Cela nuance « assez de désaccords » : un correcteur limité aux désaccords de cette horloge ne peut pas atteindre 60 % même en choisissant parfaitement ses corrections sur ce lot. À l'inverse, que la variation absolue fournisse un plafond >60 % ne la rend pas bonne : son score réellement mesuré est **55,480 %**.

Diagnostic descriptif ajouté sans nouveau fit : 1 142 hausses corrigées, mais **1 308 non-hausses transformées en erreurs** pour le contre-mouvement (37 hausses également dégradées). Le contexte seul accentue la même asymétrie (1 081 hausses corrigées, 1 229 non-hausses dégradées). Cela justifie un **témoin intercept seul** et la comparaison des rappels par classe avant de réinvestir dans le découpage ; cela ne démontre pas à lui seul que l'intercept explique la baisse.

Reproduction : placer le [module H1 épinglé](https://github.com/goldaj/trame-chartist-research/blob/cf707e0d553f423a6e2ac5e6562ed657ea1e7407/results/experiments/20261212_h1_cancellation_clock_pilot/check.py) en `h1_pilot.py` à côté de `check.py` ; depuis les entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Aucun label réservé ou cas individuel publié.