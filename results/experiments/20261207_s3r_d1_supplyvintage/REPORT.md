# D1-279 SUPPLYVINTAGE — pas de millésime d’époque retrouvé dans ce dépôt

[Protocole](../../../research/s3r_d1/PROTOCOL_279_SUPPLYVINTAGE.md) · [Code](../../../research/s3r_d1/supplyvintage_d1_279.py) · [Mesures](metrics.json)

Le [dépôt public Coin Metrics](https://github.com/coinmetrics/data) est créé en juin 2018. Sur sa branche par défaut, les filtres GitHub pour `csv/usdc.csv` et `csv/usdt_eth.csv` jusqu’au 29 décembre 2021 renvoient chacun une liste vide. Ce constat est limité à ces chemins et à l’historique actuellement publié ; il ne signifie pas que les données n’existaient pas ailleurs. Le README indique CC BY-NC 4.0. Aucun CSV, marché ou réserve téléchargé, aucune redistribution. Deux relectures identiques. Ne pas traiter la série actuelle comme une archive d'époque. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_d1.supplyvintage_d1_279 --out out/d1-279`.
