# D1-695 · BINDINGORDER

Même suite de signes, autre structure : la combinaison de deux signes opposés donne zéro, ce qui rend le résultat dépendant des parenthèses. Choisir les liaisons par similitude d'amplitude change le signe de racine dans **41,32 %** des 1 706 fenêtres ajustables par rapport à l'arbre équilibré, et **52,34 %** par rapport au témoin à amplitudes décalées. La cible J+1 reste signalée par TWIN hors ajustement.

| Variante | Exactitude équilibrée sur 1 826 jours | Corrections / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Liaisons par amplitude | 54,173 % | 70 / 77 |
| Arbre équilibré | 54,012 % | 64 / 74 |
| Amplitudes décalées | 53,580 % | 93 / 110 |
| Marges seules | 54,173 % | 52 / 60 |

Le candidat change 75 directions face aux marges, mais score identique à l'arrondi ; Brier légèrement moins bon que les marges et plus mauvais que TWIN (0,247818 vs 0,247736). Écart à TWIN −0,348 point (IC apparié mensuel 95 % [−1,877 ; +1,296]). Aucun gain établi sur les témoins et la référence. La règle change donc la lecture, pas la qualité de prévision.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/bindingorder_d1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU exactes (0,93 et 1,03 s). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.bindingorder_d1 daily695/a`, puis `b`. Fixtures et invariance au futur vérifiées, prédictions unitaires privées, réserve fermée.
