# H1 — Corriger le poids des deux bords ne fait pas gagner le modèle

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Coïncidence sans ordre | 56,167 % | 53,511 % |
| Précédence brute | 55,997 % | **53,891 %** |
| Précédence centrée | 56,049 % | 53,565 % |
| Rotation centrée | 56,346 % | 53,228 % |
| Contraste des bords seul | 56,467 % | 53,869 % |

Le centrage modifie le token sur **1 655 et 1 580** des 8 760 heures annuelles. Il ne bat CUT ni en direction ni en Brier (0,245240/0,248632 contre 0,244244/0,248220). Réparations/dégradations 417/484 puis 758/780. Écarts contre CUT : −0,782 point (intervalle par mois [−1,366 ; −0,254]), puis −0,242 ([−1,042 ; +0,680]). En 2021, l’avantage ponctuel du token brut ne dépend pas manifestement de l'ordre des événements : le contrôle qui ne retient que le contraste des bords obtient un score presque identique, sans surperformer de façon répétée.

La somme des scores centrés est exactement nulle sur les 12 rotations de chaque fenêtre testée. Les modèles précédents sont reproduits inchangés. Réserve fermée, aucun paramètre optimisé. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Preuve synthétique](../20261216_gram_phase_boundary_bias/REPORT.md).
