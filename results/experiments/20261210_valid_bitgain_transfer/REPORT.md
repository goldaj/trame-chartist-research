# VALID · BITGAIN retrouve ses frontières sur une autre place, pas son gain
Sur **716 journées appariées** de 2020–21, la lecture USD ferme 90 mots, celle en USDT 85. Les deux ferment ensemble 74 fois, à la même heure **72** fois (97,30 % des fermetures communes). Le repère et les labels restent ceux du BTC/USD ; les jours Binance ne sont jamais comptés une deuxième fois.

| Source d'ajustement → source de lecture | Précision équilibrée |
|---|---:|
| TWIN seul | 56,381 % |
| Bitstamp USD → Bitstamp USD | 56,204 % |
| Bitstamp USD → Binance USDT | 56,204 % |
| Binance USDT → Bitstamp USD | 56,204 % |
| Binance USDT → Binance USDT | 56,075 % |

Pour le transfert USD → USDT, **−0,177 point** par rapport à TWIN, IC 95 % apparié mensuel **[−0,824 ; +0,503]**. Brier 0,246490 contre 0,246670 ; ce faible écart ne confirme rien. Le calendrier 2020–21 est un sous-ensemble du lot D1-857, et le TRAIN est 2017–19 sur seulement 825 origines communes : aucun de ces bras ne constitue une validation indépendante du +0,551 point original. La plateforme et la devise changent à la fois.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_bitgain_transfer.py) · [Agrégats et SHA](metrics.json). Deux exécutions identiques, aucune réserve ni prévision par cas publiée. Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_bitgain_transfer.py`.
