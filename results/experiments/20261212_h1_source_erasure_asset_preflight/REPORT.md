# BTC, ETH et or tokenisé : perdre une plateforme n’est pas perdre un actif

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes et empreintes](METRICS.json). **7 989 heures admissibles sur 8 760** en 2021 ; archive ETH de juillet absente du lot, pas d’interpolation. BTC/USD Bitstamp, ETH/USDT et PAXG/USDT Binance spot. PAXG est un proxy, pas le contrat d’or Hyperliquid. Orthogonalité au sens algébrique seulement : cela ne démontre ni indépendance des sources ni diversité statistique des rendements.

| Règle | Fermetures | Paquets isolés déjà suffisants | Durée moyenne des fermetures | Expirations |
|---|---:|---:|---:|---:|
| Rang deux simple | 5 798 | 68,79 % | 1,38 h | 0 |
| Après perte d’un actif | 3 192 | 2,80 % | 2,49 h | 2 |
| Après perte d’une plateforme | 2 514 | 0 % | 3,10 h | 24 |

La suppression d’une plateforme laisse parfois le BTC seul : il doit alors fournir deux directions à des heures distinctes, ce qui empêche mécaniquement une fermeture instantanée. Les règles ne redonnent pas les mêmes frontières : Jaccard **44,00 %** (actif) et **31,29 %** (plateforme) par rapport au rang simple. Le rythme est donc différent ; un prochain pilote doit comparer à un témoin à durée appariée, puis tester une heure de retard permissif des entrées au lieu de supposer réception instantanée à la clôture. Pas de score calculé.

Depuis le cache des historiques, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Contrôle de préfixe et fixture réussis, calcul 0,73 s. Données de marché publiques [Binance](https://github.com/binance/binance-public-data), statistiques dérivées attribuées sous CC BY‑NC‑SA 4.0 selon [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours ou record par heure publié, aucune réserve ouverte.