# Bitstamp BTC/USD : trois mois horaires supplémentaires qualifiés
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Empreintes et comptes](aggregate.json). Les trois requêtes bornées à la période juillet–septembre 2018 sur l'[API Bitstamp](https://www.bitstamp.net/api/) ont répondu HTTP 200.

| Mois de la bougie UTC | Bougies attendues / reçues | Étiquettes interclôture appariées | Divergences |
|---|---:|---:|---:|
| Juillet | 744 / 744 | 743 | 0 |
| Août | 744 / 744 | 744 | 0 |
| Septembre | 720 / 720 | 720 | 0 |

**2 208 barres, 2 207 étiquettes appariées**, 100 % de couverture, pas de trous ni champ OHLCV incohérent. La toute première n'a pas de clôture antérieure dans ce lot. La dernière bougie a ouvert le 30 septembre à 23 h UTC et clôture le 1er octobre à 00 h : on étiquette par cette clôture. Deux sorties agrégées identiques avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python gate.py DOSSIER_JSON BANQUE_H1_GELÉE.npz`.

Ce lot peut servir à évaluer une règle figée ou étendre une fenêtre d'apprentissage par un protocole distinct. La qualification ne prouve ni l'heure historique de réception ni l'indépendance de ces dates dans l'ensemble du projet ; ne pas le présenter comme réserve confirmatoire. Pas de score ni accès à la réserve 2022–26.
