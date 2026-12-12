# J+1 : le désaccord ZEC ne fait pas mieux que le témoin retardé

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Manifeste ZEC](../20261212_h1_zec_btc_relative_disagreement/sources.json). **162 jours TRAIN, 177 jours MONITOR** en 2021. Comparaison sur les mêmes jours ; 40 désaccords, 137 accords, aucune égalité.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,955 % | 0,249737 | – |
| Correction constante | 54,955 % | 0,250445 | 0 / 0 |
| BTC seul, même garde | 54,597 % | 0,255384 | 8 / 8 |
| Désaccord BTC–ZEC | 55,588 % | 0,249639 | 6 / 5 |
| Désaccord retardé 24 h | 55,767 % | 0,251729 | 7 / 6 |

Écart du désaccord courant +0,633 point vs TWIN, IC mensuel [−1,136 ; +2,306]. Il n'améliore qu'une décision nette et perd face au témoin retardé en précision équilibrée. Résultat exploratoire, aucun bras retenu. Les fenêtres sont gardées d'une heure et l'intégrité de la cible UTC est contrôlée, sans effet des réponses MONITOR sur l'ajustement. Ni réserve ni ordre.

Depuis le checkout TRAME : `PYTHONPATH=. python results/experiments/20261212_d1_zec_guarded_disagreement/check.py DOSSIER MANIFESTE`. Les archives ZEC/USDT ici sont du spot Binance, pas le natif Hyperliquid. [Binance Public Data](https://github.com/binance/binance-public-data), [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md) et [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) sur les agrégats dérivés pour recherche non commerciale. Aucun prix ou choix par origine redistribué.
