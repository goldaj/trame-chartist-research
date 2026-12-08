# H1-551 INVERTIBLECOMPAND — résultat exploratoire

Même information que COPULASHIFT : la racine signée se décode avec une erreur maximale de 1,11×10⁻¹⁶. Changer les distances numériques change néanmoins **344 décisions** face à la lecture originale et **236** face au témoin à écarts types TRAIN appariés. La forme du codage est bien distincte d'un changement d’échelle seul pour ce décodeur.

Précision équilibrée **55,698 %** contre 55,688 % affine, 55,662 % cubique, 55,671 % original reproduit et 55,714 % CUT. Écart vs affine +0,010 point, IC95 [−0,051 ; +0,074]. Brier 0,245633 contre 0,245625 original. Aucun avantage établi à information constante.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/invertiblecompand_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/invertiblecompand_h1.py exotic551/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `d6c70d3a9897e77d81c80dfe3a5dd9bc66ac010643cf6e0bf5dec093c70f2553`. Aucun ordre.
