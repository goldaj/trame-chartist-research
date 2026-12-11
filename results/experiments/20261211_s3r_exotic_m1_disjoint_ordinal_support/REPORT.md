# H1-1312 · Support insuffisant pour tester le décodeur

Le [précontrôle effectivement exécuté](../20261211_valid_ordinal_disjoint_support/REPORT.md) compte **10 dates distinctes de fermeture TRAIN** sur 35 044 origines, contre le minimum fixé à 40. Sur 43 800 origines historiques MONITOR, dix fenêtres ferment sur neuf dates distinctes. Les clôtures sont lues jusqu’à t−3 h, sans inventer de rangs ou de bougies. Le modèle conditionnel a été écarté **avant** ajustement ; aucun score ne peut être comparé à CUT.

Le mécanisme a été testé sur historique pour la couverture, pas promu comme prédicteur. Le [code de couverture](../../../research/trame_parallel/valid_ordinal_disjoint_support.py) et le [témoin synthétique](../20261211_gram_disjoint_order_support/REPORT.md) sont les seuls outils nécessaires à ce cycle. Aucune réserve ni résultat de direction.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).