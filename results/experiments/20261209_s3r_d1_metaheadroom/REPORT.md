# D1-656 · METAHEADROOM — les cinq nouvelles familles ne peuvent pas atteindre 70 % par sélection seule

| Lecture | 1 826 jours, replis inclus | 1 614 jours communs |
|---|---:|---:|
| TWIN | 54,521 % | 53,962 % |
| Vote majoritaire de cinq pilotes | 54,521 % | 54,347 % |
| Bascule seulement à l'unanimité | 54,410 % | 53,838 % |
| **Oracle qui connaît la réponse** | **69,403 %** | **69,704 %** |

Sur le lot complet, même choisir la bonne réponse dès qu'elle figure chez un des cinq modèles ou TWIN ne suffit pas. Il manque 0,597 point à l'oracle : l'objectif demanderait 104,01 % de son gain sur TWIN. Parmi les 836 erreurs de TWIN, 273 sont corrigées par au moins une alternative (32,66 %), dont 126 par exactement une seule. Le transfert H2→H8 corrige à lui seul 72 de ces 126 erreurs uniques malgré son mauvais score global : il n'est pas redondant, mais aucun arbitre prospectif n'a appris à reconnaître ces jours.

**Conséquence :** optimiser un arbitre entre ces six prédictions ne peut pas suffire sur cette cohorte. Il faut introduire des décisions qui corrigent une partie des erreurs communes, pas simplement renforcer le vote. Limite descriptive de cet ensemble de modèles sur cet historique, pas plafond général du BTC ni performance réalisable. Aucun apprentissage ni sélection selon les résultats de l'audit. [Protocole](PROTOCOL.md), [agrégats et empreintes privées](metrics.json), [outil](../../../research/token_grammar/metaheadroom_d1_656.py). Identité des références, dates, classes, prévalences et couverture contrôlée ; deux replays exacts. Aucune réserve consultée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/metaheadroom_d1_656.py daily656/metrics.json`.
