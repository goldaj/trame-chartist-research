# H1-538 TYPEINHERIT

L'intensité des huit premières heures définit les rôles dans les huit suivantes. 34,79 % des unités sont fortes, 36,78 % de toutes les unités sont faibles avec un parent précédent. Étendre l'héritage au-delà de la voisine immédiate modifie 27 387 fenêtres (63,61 %). Ajouter l'ensemble des rôles change 284 décisions face aux marges.

BA : **55,686 %** pour l'héritage, 55,699 % pour le parent voisin, 55,709 % pour les marqueurs déphasés, 55,691 % pour les marges, 55,714 % CUT. Écart contre parent voisin −0,014 point, IC95 blocs mois [−0,088 ; +0,069], contre CUT −0,029 [−0,117 ; +0,057]. Brier 0,245634 contre 0,245632 pour le témoin déphasé. L'héritage est récupérable et causal mais ne gagne pas sur la direction.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/typeinherit_h1.py). Plis mensuels, seuil et repli CUT conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/typeinherit_h1.py exotic538/a` ; répéter avec `exotic538/b`.
