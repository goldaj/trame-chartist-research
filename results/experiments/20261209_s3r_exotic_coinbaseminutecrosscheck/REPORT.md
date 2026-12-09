# H1-890 · COINBASEMINUTECROSSCHECK

**Le contrôle ciblé est passé sur les trois dates.** Deux GET complémentaires, environ 62 Kio au total ; les réponses déjà reçues n’ont pas été redemandées. Le [miroir](https://huggingface.co/datasets/Strutf/where-is-my-crypto-going/tree/36fcf0e36b2fc8db0ad876079f924e269d33966f/parquet/btc-usd-1m) et [Coinbase Exchange](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles) concordent sur les prix d’ouverture, extrêmes, clôtures et volumes :

| Journée UTC | M1 comparées au natif sur la fenêtre préannoncée | Agrégats sur la journée entière |
|---|---:|---|
| 20 juillet 2015 ([H1-889](../20261209_s3r_exotic_coinbaseminutepin/REPORT.md)) | 192/192 négociées (48 volumes nuls hors support) | non vérifiés |
| 10 avril 2019 | 240/240, fenêtre 14:00–18:00 | 24/24 en H1 |
| 10 février 2021 | 240/240, fenêtre 10:00–14:00 | 288/288 en M5, 24/24 en H1 |

Pas de minute négociée propre à une source dans ces fenêtres. Le miroir présente 1 440 minutes positives par jour pour 2019 et 2021, mais 1 220 pour la première date de 2015. Ni le fichier le plus ancien ni un jour complet ne garantissent un corpus 2015–16 complet. Pour la suite : présélectionner des semaines identiques aux tests d’ancrage, valider l’absence de conflits à la jonction des jours et vérifier l’effectif TRAIN, séparé pour chaque place. Pas de score ni modèle à ce stade. Les contrôles ne prouvent ni l’instant de réception historique, ni des droits de redistribution, ni une validation indépendante.

[Protocole avant acquisition](PROTOCOL.md) · [Code](../../../research/token_grammar/coinbaseminutecrosscheck_h1_890.py) · [Agrégats et empreintes](metrics.json). Deux audits produisent le même JSON. Le parseur DuckDB 1.4.3 n’importe aucune extension. Depuis la racine, avec les deux caches privés : `python research/token_grammar/coinbaseminutecrosscheck_h1_890.py audit CACHE_H1_889 CACHE_H1_890 /tmp/trame-cb-check.json`. Pas de prix bruts publiés, réserve 2022–26 fermée.
