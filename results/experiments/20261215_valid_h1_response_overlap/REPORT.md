# VALID : partager les réponses aux chocs ne corrige presque aucune erreur nouvelle

Le [partage](../20261215_gram_shared_response_mass/REPORT.md) s'applique à 3 515 et 2 775 fenêtres avec chevauchement sur 8 759 par pli. Sans chevauchement, la signature respecte l'équivalence numérique avec le pilote. Même signal de choc, même normalisation et mêmes sorties CUT.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Post naïf | 56,645 % | 53,584 % |
| Post partagé | 56,678 % | 53,619 % |
| Pré partagé | 56,740 % | 53,402 % |

Post partagé contre post naïf : +0,033/+0,035 point ; intervalles [−0,081 ; +0,127] puis [−0,046 ; +0,116]. Face à CUT : 77/90 puis 103/120 réparations/dégradations. L'oracle local avec réponses gagne **0 puis 1 correction unique** par rapport au menu sans partage post ; aucun motif de sélectionner cette famille à budget égal. Causal et rétrospectif strictement séparés. Réserve fermée. [Protocole](PROTOCOL.md), [métriques](metrics.json), rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-chocs/check.py> <pilote-H1-visibilité/check.py>`.