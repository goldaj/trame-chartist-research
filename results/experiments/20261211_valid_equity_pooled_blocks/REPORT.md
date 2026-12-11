# VALID · NVIDIA et S&P 500 ne doublent pas les dates de preuve

Sur les **1 055 mêmes sessions** des [pilotes NVIDIA](../20261211_d1_nvda_first_transfer/REPORT.md) et [S&P 500](../20261211_d1_spx_first_transfer/REPORT.md), la grammaire 2/6 est en moyenne **1,59 point** sous la persistance (NVIDIA −1,52 ; S&P −1,65). Les directions réalisées ont une corrélation **0,46** et les corrections nettes quotidiennes **0,18** entre marchés.

L’intervalle bootstrap descriptif en prenant les **mêmes 51 mois** de part et d’autre vaut **[−3,35 ; +0,10] points**. En rééchantillonnant séparément les mois de chaque actif, on obtient **[−3,21 ; +0,04] points**, environ **6 % plus étroit**, sans rendre les marchés réellement indépendants. Les deux intervalles incluent zéro et le résultat n’établit aucun gain. Pour les tests de transfert multi-actifs, grouper les coupures et les rééchantillonnages par dates avant de conclure à un effet reproductible.

Deux exécutions identiques, réutilisation des seules sorties gelées ; aucune prédiction individuelle conservée dans le dépôt. [Protocole](PROTOCOL.md) · [Code](audit.py) · [Agrégats](metrics.json). Le code prend les deux scripts `replay.py` et leurs fichiers épinglés respectifs en deux paires d’arguments.
