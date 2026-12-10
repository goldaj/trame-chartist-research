# VALID — le retour centré ne couvre pas assez d'erreurs à lui seul

Même règle que GRAM/WORLD, appliquée à BTC/USD à l'horloge de chaque horizon. Les colonnes indiquent **la borne supérieure** de précision équilibrée si l'on corrige toutes les erreurs de CUT/TWIN dans le masque, sans changer aucune autre prévision.

| Masque autorisant une correction | H+1 : origines / borne | J+1 : origines / borne |
|---|---:|---:|
| Toutes les clôtures centrées | 5 692 / 61,566 % | 234 / 60,454 % |
| Frontière réellement déplacée | 1 148 / 56,930 % | 38 / 55,639 % |
| Clôture avec plus de quatre impulsions | 1 153 / 56,933 % | 39 / 55,639 % |

La nouveauté de frontière seule **ne peut pas** atteindre 60 % dans ce dispositif. Même en autorisant toutes les clôtures, il faudrait récupérer approximativement **73 % (H+1) et 92 % (J+1) du poids des erreurs accessibles**, sans ajouter de nouvelles erreurs. Cela oriente les prochains tests vers l'état du fragment encore ouvert ou le repli causal, plutôt que vers le seul déclenchement strict. Aucun score modèle, aucune raison d'élargir après coup le seuil de 10 pb.

43 800 origines H+1 et 1 826 J+1, cohorte complète, source H1 épinglée, précontrôle UTC et deux exécutions identiques ; réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_centered_budget.py`.
