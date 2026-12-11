# VALID · Support réel BTC–ETH quotidien

Après jointure exacte des deux marchés Bitfinex, du témoin retardé et des origines Bitstamp, on dispose de **203 origines TRAIN et 729 MONITOR**, dont **3 et 25 fermetures**, respectivement. ETH seul fournit 205 origines TRAIN au seuil exact. Le témoin ETH retardé en retire deux. Sur ce lot, impossible de soutenir un ajustement sur fermetures (minimum 40). Les observations admissibles excluent les trous au lieu de les reboucher. Aucune tête ajustée ni score BTC dans ce contrôle. Réserve fermée.

`OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_d1_paired_asset_coverage.py` deux fois, sorties identiques. [Fixture et protocole](PROTOCOL.md) · [Métriques](metrics.json).