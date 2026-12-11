# VALID — Pourquoi les excursions à trigrammes conservés sont si rares

Deux relectures identiques, même frontière et mêmes origines que H1-1149/D1-1049, aucune direction utilisée. L’espérance ci-dessous concerne le nombre de clôtures, pas un score prédictif.

| Horizon | Alphabet uniforme | Fréquences TRAIN seules | Transitions TRAIN | Observé |
|---|---:|---:|---:|---:|
| H+1, 43 800 origines | 251,21 | 43,58 | 31,01 | **17** |
| J+1, 1 826 origines | 10,47 | 0,61 | 0,67 | **0** |

Le neutre représente 15,21 % des lettres de TRAIN horaire et 10,63 % du quotidien, très loin de 33,33 %. À H+1, il tombe à 11,66 % sur MONITOR ; aucune fréquence de MONITOR n’est utilisée pour réajuster l’audit. Les fréquences de TRAIN à elles seules ramènent sous une clôture l’espérance quotidienne, et les transitions d’ordre un réduisent encore l’espérance horaire. L’écart horaire résiduel n’est pas attribué à une cause : les fenêtres se chevauchent et ces modèles catégoriels n’établissent pas l’indépendance. Évaluer le soutien réel avant d’entraîner un décodeur sur ce type de frontière.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_trigram_loop_support_null.py`. Réserve fermée.
