# VALID · Avec 27 changements, cette paire ne peut pas faire 60 %, même avec les réponses

Sur les mêmes 1 096 cibles, le routeur observé fait **55,398 %** (27 décisions changées). TWIN local **55,103 %**. Les deux experts rendent **59** erreurs TWIN réparables. L’oracle choisit à chaque origine, sans coût temporel, mais avec les vraies réponses.

| Contrainte appliquée à l’oracle | Précision équilibrée maximale |
|---|---:|
| Aucune, 59 corrections | 60,455 % |
| Au plus 27 changements, librement placés | 57,725 % |
| Quotas annuels observés | 57,725 % |
| Quotas observés par mois et côté TWIN | 57,120 % |
| Routeur réel à 27 changements | 55,398 % |

Écart total 5,058 points : **2,730** dus au budget trop petit, **0,605** à l’allocation mensuelle/côté et **1,723** au placement des changements à budget et allocation donnés. L’autre routeur (28 changements) plafonne à 57,810 % au seul budget. Pour 60 %, il faudrait ici au moins **54 changements parfaitement placés sur 59 corrections possibles**, et zéro erreur créée pour ce minimum ; en 2019, même l’oracle libre reste à 58,533 %. Choisir mieux ne suffit pas au volume observé, mais élargir sans filtre n’est pas une solution : dans le pilote, commuter partout donne seulement 54,515 %. Tester plutôt une réserve de corrections réellement différentes ou une politique à couverture mesurée avec témoin de volume. Ce diagnostic ne requalifie ni le score réel ni le statut de la réserve.

Rejouer depuis le corpus pré-2022 avec `PYTHONPATH=. python check.py chemin/d1_diverse_pair_router/check.py chemin/d1_budget_diversity/check.py chemin/menu_familles/check.py chemin/d1_rearmed_return_counts/check.py chemin/d1_signed_run_normal_form/check.py chemin/d1_extrema_timestamps/check.py` ; aucun prix ou cas individuel diffusé.
