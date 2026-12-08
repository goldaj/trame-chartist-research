# D1-432 TERNARYGATE
Comparer corps et mèches aux mêmes heures huit heures plus tôt. Une lettre signée n'apparaît que si les deux dimensions confirment la même variation. [Protocole](PROTOCOL.md) gelé avant calcul (`ce2c78d`), garde deux heures, 1 826 origines / 1 706 ajustables. 58,06 % des paires sont neutres contre 49,71 % avec la mèche déphasée ; la rotation modifie 1 374 résumés (80,54 %). En revanche la règle dite assouplie donne des **matrices de token et prévisions exactement identiques**. Les deux règles ne peuvent différer que si une seule dimension vaut zéro ; à la résolution de ce token, cette distinction ne fournit rien dans le lot.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Accord strict | 53,640 % | 0,247445 |
| Accord assoupli | 53,640 % | 0,247445 |
| Mèches déphasées | 52,292 % | 0,247735 |
| Marges seules | 53,114 % | 0,247472 |
| TWIN | 54,521 % | 0,247736 |

314 décisions modifiées face à TWIN. Écart −0,881 point (IC apparié mensuel 95 % [−2,565 ; +0,903]). Le Brier est descriptivement meilleur, pas de gain de direction ni d'avantage attribuable à la règle stricte. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/ternarygate_d1.py) et [métriques](metrics.json). Fixtures égalités et contradictions, déphasage à marges fixes et causalité. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ternarygate_d1 daily432/a
```
