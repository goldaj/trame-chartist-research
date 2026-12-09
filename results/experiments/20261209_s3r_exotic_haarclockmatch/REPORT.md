# H1-874 · HAARCLOCKMATCH

Le grand écart entre M1 et M5 venait largement de **quand l’algorithme vérifiait le changement**, pas seulement de l’agrégation des bougies. Aux mêmes durées (10/20/40 min), la minute ferme 15 264 heures ; limiter les fermetures à la grille M5 donne 3 728 ; imposer en plus que l’état antérieur remonte à cinq minutes donne **175 heures**, presque autant que les **172** de l’agrégat M5.

| Bras sur 43 800 origines | Émissions | Direction, TRAIN long |
|---|---:|---:|
| A. M1, vérification à 1 min, état précédent à 1 min | 15 264 | 55,662 % |
| B. M1, vérification à 5 min, état précédent à 1 min | 3 728 | 55,624 % |
| C. M1, vérification à 5 min, état précédent à 5 min | 175 | 55,712 % |
| D. Bougies M5, mêmes instants et antécédents que C | 172 | 55,703 % |
| CUT | — | 55,714 % |

Même fréquence ne veut pas dire mêmes heures : **C et D n’en partagent que 10 sur 337 distinctes** (327 heures en désaccord sur la présence d’une coupe). Les corps M1 sommés ne comprennent pas les écarts entre ouverture et clôture de deux minutes consécutives, tandis qu’un corps M5 en absorbe certains ; ce contrôle n’isole pas la contribution de chaque écart. A est sous CUT de −0,052 point (IC 95 % par blocs mois [−0,128 ; +0,026]). Le bras D reproduit exactement les agrégats M5 de H1-873 sur les deux TRAIN. Aucun gain établi, pas de grammaire ajoutée.

[Protocole](PROTOCOL.md) prépublié (`2616290755f45b328bd75419558bf16e6c8132c2`), [code et fixtures](../../../research/token_grammar/haarclockmatch_h1_874.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`49502351bf33bd025336952b7156031d6542024c76c63c96b573eff09f3fc9dd`) et des sorties privées (`57de53dd24e9468b00bc792d305abd9acb669c7dca5f6c89fc96000db0e41380`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.haarclockmatch_h1_874 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
