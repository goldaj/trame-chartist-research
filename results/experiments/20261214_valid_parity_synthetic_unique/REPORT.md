# VALID : parité et corps synthétique, les corrections inédites ne dépassent pas le hasard apparié

Sur **361 jours communs de 2021**, TWIN est à 55,997 % (sous-ensemble, pas référence globale). Le corps synthétique entraîné en 2017–19 corrige 17 erreurs et en introduit 13. Comparaison aux votes de consensus entraînés sur 2020 :

| Consensus | Corrigés / détériorés | Corrections communes | Ajouts du synthétique | Ajouts placebo P5 / P50 / P95 | Oracle rétrospectif |
|---|---:|---:|---:|---:|---:|
| BTC Bitstamp + ETH Kraken | 31 / 21 | 9 | 8 | 7 / 11 / 15 | 66,829 % |
| BTC et ETH Kraken | 17 / 16 | 6 | 11 | 8 / 12 / 16 | 63,755 % |

Le score oracle augmente uniquement parce qu’il connaît les réponses ; les deux ajouts réels restent sous la médiane des activations permutées par mois/classe TWIN. Ne pas promouvoir le couple comme routeur. Pour reproduire, utiliser comme deux premiers arguments les scripts de `20261214_d1_kraken_parity_replication/run.py` et `20261214_d1_kraken_native_triangle_heads/replay.py` (SHA-256 `751f08aa85d26e293c4b36d620cf8a808b6bcee770765914b54acb850c57af41`, `b1b96fb5edcea9cb8ea623f5f1a1a34452a7be58147b7c246416c0ee2568dab4`), puis ETH/USD Kraken préfixe, répertoire Bitstamp m1 2017–21, NPZ TWIN épinglé, BTC/USD Kraken préfixe, ETH/XBT Kraken préfixe. Aucun fichier de décisions ou de prix publié. Aucun fit sur 2021 ou consultation de réserve.
