# J+1 — le corpus long change le classement, pas seulement le seuil

Sur les mêmes **727 jours 2020–21**, recaler l'intercept du modèle 2013–2016 uniquement avec TRAIN 2016, sans changer l'ordre de ses probabilités, **ne le rapproche pas** du modèle entraîné sur 2016 seul. Référence TWIN locale : **56,487 %**.

| Bras | Long | Long + intercept 2016 | 2016 seul | Spearman long / 2016 | Décisions déplacées par l’intercept |
|---|---:|---:|---:|---:|---:|
| Prix | 46,346 % | 46,521 % | 56,541 % | −0,589 | 3 |
| Quantités | 47,986 % | 47,986 % | 56,251 % | −0,321 | 0 |
| Syntaxe des records | 48,992 % | 48,865 % | 55,371 % | −0,271 | 1 |

La syntaxe du long corpus prédit 52,82 % de hausses avant et 52,68 % après recalage, contre 48,01 % avec TRAIN 2016. Brier long **0,25137** et recalé **0,25139**. Son IC95 % par mois après recalage contre TWIN reste négatif [−12,188 ; −2,679] points. La comparaison de rangs n’utilise pas les cibles de MONITOR ; la baisse de BA est mesurée séparément. La calibration du niveau ne corrige donc pas le problème mesuré ici. L’apprentissage reconstruit un ordre différent ; le test n’identifie pas la cause et n’autorise pas d’inverser les scores après coup.

La bissection ramène la moyenne pondérée des probabilités TRAIN 2016 à 0,5 ; les classements du long sont vérifiés identiques avant/après. Aucune réserve ni export individuel. Une prochaine piste distincte est de vérifier quelles familles de variables transportent leur **ordre relatif** entre périodes pré-2022, avant d’ajouter plus de données ou de régler un seuil supplémentaire.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps python training_depth_offset_bridge.py` dans le checkout de recherche. [Protocole](PROTOCOL.md).
