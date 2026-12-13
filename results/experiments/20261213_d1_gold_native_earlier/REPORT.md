# J+1 : l'avantage du transfert PAXG ne se retrouve pas au même niveau

[Protocole gelé avant calcul](./PROTOCOL.md), commit `7792cdda72695f06975d750476c0ca30d1c9645e`. **69 jours TRAIN**, **94 jours communs évalués** au premier semestre 2021. Échantillon conditionné aux fenêtres continues et à la disponibilité des deux paires : six clôtures horaires irrégulières rejetées (trois par paire), pas d’imputation. La cible primaire est le prochain signe quotidien UTC BTC/USDT au comptant, pas BTC/USD Bitstamp ni un rendement en or. Les deux directions natives divergent 50/94 jours (53,2 %).

| Entrée et modèle (cible BTC/USDT) | Précision équilibrée | Brier | Réparations / erreurs ajoutées |
|---|---:|---:|---:|
| BTC local, 4 descripteurs | 50,679 % | .27430 | référence |
| BTC local, 8 descripteurs | 50,679 % | .28069 | 11 / 11 |
| **Transfert PAXG natif → BTC** | **50,951 %** | .26718 | 21 / 20 |
| BTC exprimé en PAXG, même cible BTC/USDT | 53,714 % | .27582 | 19 / 16 |

Le contraste primaire retombe à **+0,272 point**, IC apparié exploratoire par mois **[−9,25 ; +15,63] points**, contre **+5,055 points** au [pilote du second semestre](../20261213_d1_gold_native_transfer/REPORT.md). Le ratio fait +3,034 points de précision équilibrée mais dégrade Brier ; IC [−6,65 ; +14,94]. Dans l’autre sens, BTC→PAXG passe à 55,752 % contre 48,234 % PAXG local (29 réparations, 21 nouvelles erreurs ; intervalle [−6,59 ; +17,29] points). Tous les intervalles sont descriptifs ; petit nombre de blocs et de jours, et fenêtres déjà potentiellement vues par d’autres essais. Ce test n’établit ni un avantage directionnel stable ni l’absence d’un effet. Ne pas retenir le transfert comme correcteur global ou déplacer la fenêtre pour gagner des points. Une piste distincte serait de comparer des actifs à historique continu et un contrôle de diversité d’erreurs avant le choix du modèle.

**Rejeu.** [Script](./check.py), [résultats et SHA-256 des 20 archives](./metrics.json). À la racine du dépôt, `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python results/experiments/20261213_d1_gold_native_earlier/check.py CHEMIN_DONNEES` ; placer BTCUSDT et PAXGUSDT dans les deux dossiers d'entrée définis par le script avec leurs CHECKSUM Binance. Contrôle minuit exécuté et perturbation de clôture sans modification des descripteurs 23:00 à l'origine vérifiée pour chaque paire. Aucune réserve 2022–26 ni donnée privée.
