# H1-743 · ORDERCAL — ordonner la correction ne suffit pas

**55,687 % contre CUT 55,714 % sur 43 800 origines** (−0,027 point, intervalle par mois [−0,327 ; +0,245]). 1 406 corrections, 1 415 dégradations. La contrainte monotone obtient descriptivement un meilleur Brier : 0,245466 contre 0,245642 ; ce n'est pas une amélioration de direction. Les classes sans contrainte atteignent 55,648 %, la correction Ridge du même champ 55,685 %. Les écarts appariés restent compatibles avec zéro.

Sur 59 plis ajustés, la fonction croît dans 17 et décroît dans 42, suivant uniquement le fit passé. Sept classes occupées en médiane se réduisent à trois groupes sous la contrainte. Les bras ne partagent pas nécessairement la même régularisation (le témoin linéaire est centré et pénalisé), mais utilisent le même champ et les mêmes origines. Une hypothèse d'ordre stable universel n'est pas confirmée.

[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/ordercal_h1_743.py). Test artificiel de regroupement pondéré et contrôle du futur ; deux replays exacts. Aucune réserve consultée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ordercal_h1_743.py exotic743/a`.
