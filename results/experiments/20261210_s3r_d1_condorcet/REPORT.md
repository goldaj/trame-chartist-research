# D1-853 · CONDORBAR : trois classements dont le vote tourne en rond
Le mot se ferme dès que la majorité du classement par corps, plage et volume fait un cycle entre les trois dernières bougies. Cette propriété ne sélectionne pas le triplet le plus convaincant après coup : elle utilise le premier triplet admissible déjà fermé. Les trois voix n'ont pas la même unité ; chaque voix ne transmet qu'un ordre. Aucun duel du cycle ne peut être unanime : les deux autres arêtes au moins majoritaires doivent partager un juré, dont l'ordre transitoire contredirait alors l'arête unanime. Le champ d’unanimité est donc redondant sur les seuls cycles.

| Variante | Précision équilibrée sur 1 826 origines |
|---|---:|
| TWIN | 54,521 % |
| Cycle de majorité, TRAIN 2013–16 | 54,351 % |
| Cycle de majorité, TRAIN 2015–16 (secondaire) | 54,250 % |
| Mêmes frontières sans contenu (long) | 54,334 % |
| Trois duels non unanimes sans exigence de cycle (long) | 53,283 % |
| Volume décalé d'une heure (long) | 53,376 % |

**418** fermetures (22,89 %), contre **1 736** pour le témoin sans exigence de cycle. Le candidat principal change 47 décisions. Écart de **−0,169 point**, IC 95 % apparié mensuel **[−0,841 ; +0,485] point**. Brier 0,247567 contre 0,247736 ; aucun gain de direction établi. Échantillon exploratoire, réserve 2022–26 fermée.

Protocole [prépublié](https://github.com/goldaj/trame-chartist-research/commit/fdb5e9ccdfa9d19c4bcad5aa14204d33c07c6196) avant calcul. Fixtures cycle, classement linéaire, égalité, unités et futur ; deux exécutions CPU strictement identiques. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/condorbar_d1_853.py) · [Agrégats](metrics.json). Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/condorbar_d1_853.py out/condorbar`. Les fichiers par cas restent privés.
