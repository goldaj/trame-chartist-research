# J+1 · La bascule différée ne bat pas la candidate figée

Sur **1 826 jours**, la bascule rapide fait **54,741 %** (28 réparations, 23 erreurs ajoutées), contre **54,521 %** pour TWIN. Si l’on attend sept jours de plus, **54,910 %** (28/21). Les deux intervalles sur l’écart à TWIN incluent zéro et les deux bras sont sous la candidate figée, **55,707 %**, dont le rejeu reproduit 89/66. Ce dernier chiffre n’est pas validé après correction des choix multiples dans [l’audit d’origine](../20261211_valid_transposition_wick_leaveyear/REPORT.md). La bascule ne le rend pas plus fiable : elle renonce à une partie des corrections sur cet échantillon.

Les deux bras choisissent la candidate sur 542 origines, mais n’altèrent que 51 et 49 décisions, à des dates distinctes. Les résultats d'une origine ne peuvent entrer qu'après la clôture de sa cible et strictement avant l'origine suivante où ils sont consommés. Contrôles UTC et mutations de préfixes conformes. Aucun nouveau fit, aucune lecture de réserve.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json) · [UTC](utc_fixtures.json).
