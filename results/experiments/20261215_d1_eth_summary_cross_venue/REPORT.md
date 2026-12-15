# D1 · Le résumé simple ETH/BTC ne bat pas TWIN entre places

Réplique exploratoire du [résumé marginal](../20261215_d1_ethusd_summary_ablation/REPORT.md), avec mêmes dates admissibles pour chaque place. L'obligation d'avoir **25 closes consécutives**, dont les journées Binance de 24 heures valides, réduit fortement les fenêtres utilisables : **130/184 jours** en 2020 S2 (TRAIN seulement **62**) et **211/365** en 2021 (TRAIN **211**). Sur le reste, tous reviennent à TWIN. Les séries se recouvrent sur **715** clôtures quotidiennes, mais le chevauchement simple n’est pas le nombre de fenêtres utilisables.

| BTC hausse J+1 | 2020 S2 | 2021 |
| --- | ---: | ---: |
| TWIN | 55,903 % | 55,698 % |
| Bitstamp BTC seul | 57,837 % | 54,693 % |
| Bitstamp BTC + ETH (USD) | 56,200 % | 55,295 % |
| Binance BTC seul | 57,837 % | 54,974 % |
| Binance BTC + ETH (USDT) | 56,200 % | 55,576 % |
| ETH synthétique USD + BTC Bitstamp | 56,200 % | 55,295 % |

Ajouter ETH ne donne pas un gain reproduit face au BTC seul : en 2021 +0,602 point des deux côtés (IC95 appariés recouvrant zéro), mais en 2020 S2 le score baisse de −1,637 point. Le témoin synthétique ne constitue pas une source indépendante puisqu’il réutilise BTC/USD Bitstamp. La quote et la place changent ensemble ; la couverture du panel contraint cette comparaison et **ne permet pas d’invalider à elle seule une hypothèse ETH sur une cohorte plus complète**. En l’état, aucun avantage robuste face à TWIN.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette D1> <pilote aire H1> <pilote aire D1> <dossier ETH/USD> <pins Binance> <dossiers zips et CHECKSUM>`. Précontrôle UTC passé, aucune réserve ni sortie individuelle.