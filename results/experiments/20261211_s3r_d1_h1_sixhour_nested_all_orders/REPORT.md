# D1-1210 · Le parseur plus complet ne bat pas le témoin

Sur **1 826 jours**, ordres simultanés compatibles **53,648 %**, TWIN **54,521 %**, même parseur sans simultanéités **54,495 %**, histogramme **54,377 %**, durée à frontière identique **53,699 %**. Delta primaire **−0,872 point**, IC95 % mensuel **[−2,755 ; +0,992]**. 276 décisions changées. **1 590/1 826** fenêtres ferment (87,08 %), loin des 27 de D1-1208, mais les parseurs ont aussi des politiques de réinitialisation différentes. Pas de valeur prédictive établie.

Précontrôle UTC, 72 rendements/volumes fermés jusqu’à t−2d, égalité d’énumération JS. Port du mécanisme H1-1311, sans incrément du registre. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_nested_all_orders_d1_1210.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).