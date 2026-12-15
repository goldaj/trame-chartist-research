# VALID : supprimer les chaînes redondantes n’améliore pas la prédiction H+1

On garde les seuls franchissements sans intermédiaire de même sens. Il y a au moins une suppression dans 7 534 et 8 242 fenêtres de 8 759, médianes de 22 puis 30 arêtes éliminées. Les contrôles internes vérifient que chaque relation indirecte existe dans le graphe original et que les signatures sans suppression restent identiques. Même régime, même décodeur et même information que le pilote initial.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Base non orientée | 56,600 % | 53,464 % |
| Toutes les arêtes orientées | 56,436 % | 53,458 % |
| Couvertures réelles | 56,540 % | 53,492 % |
| Couvertures inversées | 56,368 % | 53,469 % |

Les couvertures ajoutent +0,104/+0,034 point au graphe orienté intégral ; intervalles [−0,078 ; +0,273] et [−0,100 ; +0,159]. Face à CUT : 140/165 et 130/158 réparations/dégradations. L'oracle local menu complet ne récupère que **5 puis 0** décisions uniques grâce à ces couvertures, à comparer à des milliers d'erreurs de référence. Le retrait des chaînes redondantes se justifie pour la représentation, pas pour un gain confirmé. Réserve fermée. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-plages/check.py> <pilote-H1-visibilité/check.py>`.