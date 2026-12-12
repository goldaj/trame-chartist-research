# Le petit gain du consensus J+1 résiste au retrait d’un mois, sans atteindre 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Vote à deux voix gelé](../20261212_d1_three_signal_router/REPORT.md). **183 jours**, juillet–décembre 2021 uniquement. Le gain de **+1,980 point** du consensus sur TWIN donne un intervalle descriptif de différence **[+0,252 ; +3,702] points** sur **46 656 rééchantillonnages mensuels** de ces mêmes six blocs. Les six retraits d'un mois gardent un écart brut positif (de **+1,316 à +2,563** points). Au moins une correction dans chacun des six mois, au moins une dégradation dans quatre.

Ce contrôle montre que les **8 corrections et 4 dégradations** ne proviennent pas toutes d'un mois. Six blocs et 12 interventions ne constituent ni un test indépendant ni une preuve de généralisation. La règle totale reste à **56,788 %** sur ce lot ; pas de promotion, pas de réentraînement et pas de résultat à 60 %. Ne pas sélectionner une période ou une nouvelle variante à partir de ces tirages. Réserve fermée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_d1_three_signal_blocks/check.py PILOTE_ROUTEUR [ARGUMENTS_DU_PILOTE]`.