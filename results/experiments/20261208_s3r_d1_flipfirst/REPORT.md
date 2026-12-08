# D1-436 FLIPFIRST
Sélectionner **les jours où changer la direction**, pas seulement un autre expert. [Protocole](PROTOCOL.md) gelé avant calcul (`1fbae76`). 1 826 origines, classes non-hausse / hausse **843 / 983** vérifiées sur les archives locales. Dix suites distinctes de D1-400/401. 731 désaccords potentiels et 325 corrections en connaissant les réponses : plafond descriptif 72,260 %. Après le minimum TRAIN de 90 désaccords, 626 sont ajustables, dont 274 réparables : plafond **69,463 %**, déjà sous 70 % indépendamment de la règle de sélection.

Vérification des routeurs précédents : D1-335 a modifié 380 probabilités mais seulement 52 directions (23 corrections, 29 dégradations ; un veto parfait sur ses propres bascules aurait donné **55,750 %**). D1-401 : 318 bascules, 146 corrections, 172 dégradations ; veto parfait sur ces bascules **62,420 %**. Il faudrait au moins 261 corrections sans dommage à 70 %, même en supposant la pondération la plus favorable de tous les jours. Ces plafonds utilisent la réponse et ne sont pas des scores.

| Même quota primaire, deux bascules sur quatre désaccords | Bascules | Exactitude équilibrée | Brier |
|---|---:|---:|---:|
| Marge, dissidents et contraste de courbe | 312 | 51,555 % | 0,248185 |
| Même modèle, contraste retardé d'un jour | 314 | 52,877 % | 0,247931 |
| Marge et dissidents | 313 | 51,207 % | 0,248168 |
| Marge seule | 313 | 52,538 % | 0,248125 |
| Contraste ajouté à TWIN sans routage | 38 | 54,080 % | 0,247774 |
| TWIN | 0 | 54,521 % | 0,247736 |

Les quatre bras ont exactement 312 bascules sur les 156 blocs complets ; le bloc terminal a deux jours et laisse une différence **jusqu'à deux**, pas une comme indiqué dans le protocole. Les trois quotas du candidat donnent respectivement 53,359 %, 51,555 % et 50,055 % pour 156, 312 et 469 changements. Au quota primaire : 130 corrections, 182 dégradations ; −2,966 points face à TWIN (IC mensuel 95 % [−4,778 ; −1,224]). Rien n'établit que le contraste améliore le choix à quota apparié. Forcer des places garantit la comparaison de budgets, pas un routeur efficace. Le prochain essai devra offrir soit des désaccords plus utiles, soit des modèles qui proposent effectivement un autre signe sur davantage de jours, sans imposer des bascules ou traiter un oracle comme une prévision.

[Code](../../../research/token_grammar/flipfirst_d1.py) et [métriques](metrics.json). Fixtures : quota, causalité des scores, retard ; deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet. Réserve fermée.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.flipfirst_d1 daily436/a
```
