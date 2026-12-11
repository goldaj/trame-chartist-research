# VALID — Fusion gelée de deux grammaires : plafond inférieur à 60 %

Deux relectures identiques, mêmes origines et seuils ; aucun réajustement.

| Règle | H+1 | J+1 |
|---|---:|---:|
| CUT / TWIN | 55,714 % | 54,521 % |
| Moyenne des deux probabilités | 55,745 % | 53,766 % |
| Correction si les deux changent la décision | 55,725 % | 54,614 % |
| Moyenne à champs spécifiques masqués | 55,736 % | 53,927 % |
| Plafond du choix parfait parmi CUT/TWIN et les deux prédictions globales | **56,108 %** | **59,063 %** |

La moyenne vaut +0,031 point à H+1 (IC par mois [−0,043 ; +0,104]) et −0,754 point à J+1 [−1,955 ; +0,403]. Le consensus quotidien est seulement +0,093 point brut. Aucun gain robuste.

Les deux modèles globaux s’accordent entre eux sur 99,58 % des heures et 94,91 % des jours. Leur union modifie 337 heures (172 réparations potentielles) et 194 jours (83 réparations potentielles). Même sélectionner, après coup, chaque bonne décision accessible sans introduire d’erreur ne peut atteindre 60 %. **Ce plafond vaut uniquement pour choisir parmi ces décisions gelées**, pas pour une nouvelle tête, un nouvel ensemble ou un signal capable de changer d’autres décisions. Il est donc plus utile de renouveler les signaux que d’optimiser un routeur entre ces deux pilotes.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_pair_fixed_fusion_ceiling.py a` puis `b`, avec les deux sorties privées gelées. Réserve fermée.
