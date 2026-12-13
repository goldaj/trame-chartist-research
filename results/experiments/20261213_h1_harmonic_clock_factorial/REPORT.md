# H1 · HARMONIC : l’écart de direction vient de l’apprentissage, pas de l’horloge de lecture

Sur **43 800 origines** appariées, on croise horloge physique P (neutres comptés) et horloge active A (neutres sautés). Les deux variantes modifient les champs sur 329 des 35 044 heures TRAIN, mais seulement sur 18 heures évaluées.

| Horloge TRAIN | Horloge de lecture | Précision équilibrée |
|---|---|---:|
| P | P | 55,686 % |
| P | A | 55,686 % |
| A | P | 55,670 % |
| A | A | 55,670 % |
| CUT | — | **55,714 %** |

**À tête fixe, changer la coupe à la lecture ne change aucune direction**, même sur les 18 origines. Les probabilités restent exactement identiques hors de ces 18, sans exiger une identité probabiliste sur ces 18. Changer l’horloge TRAIN à encodage fixe change **35 directions**, toutes sur des champs identiques à l’inférence, dont **14 corrections et 21 dégradations** (−0,016 point ; IC apparié [−0,045 ; +0,014] point). C’est un exemple où l’effet observé du système vient entièrement de la tête entraînée pour la **direction**, sans démontrer de gain ni une invariance universelle aux horloges.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux reprises déterministes après vérification des diagonales sur les deux archives originales H1-975 ; reste la cohorte historique 2017–21 ; aucune réserve ouverte. `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python run.py <archive-originale-H1-975>`. Aucune prévision par date ni prix publiés.
