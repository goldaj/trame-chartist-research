# VALID — Branches D1-129 sans parent admissible

Les quatre enfants de profondeur 4 qualifiés par le premier audit réduisent la perte logarithmique par rapport à la racine dans les deux blocs qui ont servi à les choisir, de **1,763 bits sur 86 cas** (2015) puis **0,510 sur 83** (2016). Le parent de profondeur 1 passe de +0,227 à −0,273 bits ; le signe enfant/parent s’oppose dans 21/86 puis 16/83 cas. Aux profondeurs 2 et 3 le gain contre racine change de signe entre les blocs. Les mêmes observations peuvent figurer à plusieurs profondeurs, on ne cumule donc pas les supports.

Cela localise une faiblesse possible du rejet parental systématique, mais les blocs ont servi à sélectionner les branches : aucune validation hors échantillon, aucun score BTC comparatif nouveau, nul besoin de rouvrir le MONITOR. Prochain test possible : choix des routes et estimation entièrement internes sur un nouveau découpage antérieur à 2017, avec comparaison contre la racine et un contrôle de multiplicité.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_d1_orphan_child_audit.py).
