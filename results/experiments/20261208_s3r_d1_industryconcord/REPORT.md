# D1-525 · INDUSTRYCONCORD

Les pilotes G.17 [H+1](../20261208_s3r_exotic_industrypulse/REPORT.md) et [J+1](../20261208_s3r_d1_industryday/REPORT.md) sont alignés par annonce et jour UTC, et non par leur étiquette. 43 annonces communes, 129 origines J+1 et 2 723 origines H+1. Aucun réentraînement et aucune transformation de prévision horaire en prévision quotidienne.

Cinq annonces améliorent la fraction de bonnes réponses face aux deux repères, deux la dégradent aux deux horizons, six donnent des signes opposés. Les 30 autres ont un écart nul à au moins un horizon. Corrélation des rangs **−0,076**, IC95 descriptif par blocs de trois annonces [−0,395 ; +0,235]. Témoin H+1 de l’édition précédente : +0,019. Aucun début de convergence convaincant ; les trajectoires BTC utilisées peuvent se recouper et les labels H+1/J+1 restent distincts. Les diagnostics ne justifient pas de faire voter l’horaire sur le quotidien ou l’inverse.

Deux audits identiques et alignement exact avec les deux références. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.industryconcord_d1` après replay des deux pilotes. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/industryconcord_d1.py)
