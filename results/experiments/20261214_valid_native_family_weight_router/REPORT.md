# Pondérer les familles plutôt que les modèles : effet négligeable

Archives vérifiées, seuils natifs, regroupement des dissidences à Jaccard ≥0,80 appris sur 2017–18 uniquement après déduplication sur ce même TRAIN. **235→224 familles** (H+1, 26 279 heures) et **209→204 familles** (J+1, 1 095 jours). Maximum trois voix dans une famille H+1 et deux J+1. Sur le MONITOR 2019–21, la majorité change exactement **7 heures et 1 jour** selon qu’on donne le même poids aux familles ou aux modèles. Aucun de ces regroupements n’est choisi en fonction de la réponse future.

| Décision à chaque origine | H+1 | J+1 |
|---|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % |
| Majorité membres | 55,940 % | 54,281 % |
| Majorité familles | 55,937 % | 54,379 % |
| Routeur marge seule | 55,964 % | 54,754 % |
| Routeur marge + fraction membres | 55,905 % | 54,315 % |
| Routeur marge + fraction familles | 55,901 % | 54,315 % |
| Oracle aux réponses connues, par origine | 90,872 % | 97,686 % |

La fraction par familles ne fournit pas de gain contre le repère : 196 corrections/222 dégâts H+1, 27/35 J+1, IC95 % du différentiel [−0,256 ; +0,121] et [−1,912 ; +0,650] points. À J+1 les deux routeurs à votes donnent la même décision sur toutes les dates. À cet unique seuil de ressemblance, le problème n’est donc pas résolu en donnant moins de poids aux quasi-copies. On ne conclut rien sur un regroupement causal par source réellement différente. Changements de branche calculés en appliquant une convention d'identifiant au sein de la famille de plus forte dissidence ; toute branche dissidente porte le même signe binaire.

Fixtures de Jaccard, ordre, coupure TRAIN, garde pré-2022 et empreintes passées. Pas de retuning ni sortie par origine. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_native_family_weight_router.py RACINE MANIFESTE COUVERTURE SEUILS_MANUELS SEUILS_STATIQUES`.
