# H+1 : trois écritures des mêmes taux, la même prévision après blanchiment

4 416 heures H2 2021 appariées, 4 392 couvertes par 126 éditions ; TRAIN 3 737 heures/109 éditions. Pas de nouvelle source.

| Ridge | BA | Corrections / dégradations |
|---|---:|---:|
| CUT | 54,950 % | — |
| Nominal/réel, standardisation par colonne | 54,473 % | 39/60 |
| Réel/compensation, standardisation par colonne | 54,361 % | 34/60 |
| Les trois, standardisation par colonne | 54,383 % | 39/64 |
| Chacune des trois écritures, blanchie sur TRAIN | 54,407 % | 44/68 |

Seules les coordonnées changent, mais la standardisation marginale et le ridge donnent 35 ou 38 décisions différentes du nominal/réel. Après blanchiment, aucun désaccord : au plus 2,0e−15 entre probabilités. Les différences de décision entre bases avec ridge marginal sont donc des effets de géométrie de la pénalisation, pas des innovations observables. Même perdant avec blanchiment : −0,543 point, IC mensuel 95 % [−0,747 ; −0,332]. Brier brut blanchi 0,247763 contre 0,247815, sans gain directionnel. Six blocs mensuels et panel déjà exploré : pas de validation indépendante.

Rejeu : depuis le bac, fournir au PYTHONPATH les helpers [check.py du panel SPF](../20261212_h1_spf_tips_factor/check.py) renommé `h1.py` et [check.py de rang](../20261212_world_rate_factor_effective_rank/check.py) renommé `world_rate_rank.py`, puis `OPENBLAS_NUM_THREADS=1 python /chemin/check.py /chemin/archives_2021`. Toutes sources/prévisions de référence épinglées SHA-256. Aucune réserve 2022–26.
