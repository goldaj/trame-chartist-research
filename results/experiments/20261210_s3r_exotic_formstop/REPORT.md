# H1-947 · FORMCUBE-STOP : couper plus tôt double les émissions, sans meilleur score

Le parseur tourne en continu, avec amorçage historique d’une journée avant le premier repère 2013 et remise à zéro après un trou. Une phrase se termine au succès ou dès que la suite ne peut plus produire un mot valide. La prédiction utilise au cut t−3 h le dernier mot effectivement clos.

Sur **43 800 origines** : le parseur d’impossibilité donne **7 397 émissions**, dont 86 réussites, avec durée moyenne de 5,92 h ; le témoin qui attend 12 en cas d’échec donne **3 652 émissions**, dont 38 réussites, durée moyenne de 11,99 h.

| Variante, TRAIN long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| FORMCUBE-STOP complet | 55,719 % |
| Durée/âge aux mêmes frontières | 55,678 % |
| Même durée/âge + type victoire/échec | 55,678 % |
| Attendre 12 en cas d’échec | 55,709 % |
| Fenêtre de 6 h | 55,746 % |

Le long corrige 251 décisions et en dégrade 246 : Δ +0,005 point, IC apparié [−0,084 ; +0,089]. Brier 0,245645 contre 0,245642 ; le type succès/échec change peu le score à durée identique. Le témoin fixe donne un meilleur chiffre brut et la rare classe succès ne prouve aucun effet. Le gain de couverture et le gain directionnel restent deux résultats distincts.

Fixtures succès/échec, trou et suffixe ; deux lectures CPU identiques. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/formstop_h1_947.py) · [Agrégats](metrics.json). Réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/formstop_h1_947.py out/formstop`.
