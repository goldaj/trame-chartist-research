# WORLD · 1 281 origines quotidiennes Bitfinex USD exploitables en TRAIN

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_d1_bitfinex_train_archive.py). Deuxième requête publique bornée pour cette source, après [le lot de transfert 2020–21](../20261211_world_d1_bitfinex_source/REPORT.md). La réponse compte **1 345 bougies** de 2013-03-31 à 2016-12-11 et 7 dates internes absentes. Aucune hypothèse sur le premier trade à partir de la première bougie livrée ; aucune interpolation des manques.

Après réindexation à la clôture UTC et fenêtre causale de 31 jours finissant à t−3, **1 281/1 441 origines (88,90 %)** de TRAIN sont complètes. Ce support permet de tester une *hypothèse distincte* : ajuster la même tête sur un flux Bitfinex antérieur, puis le comparer à Bitstamp sur les mêmes dates d'ajustement et d'évaluation. Ne pas confondre cela avec le [premier transfert gelé](../20261211_valid_d1_nominal_bitfinex/REPORT.md), qui n'a rien ajusté sur Bitfinex. Comparer source des variables, source du masque et taille d'ajustement au même support ; aucun score ne justifie une sélection sur MONITOR.

[Empreintes et décomptes](metrics.json). Aucun fit ni accès à la réserve ; prix non publiés.
