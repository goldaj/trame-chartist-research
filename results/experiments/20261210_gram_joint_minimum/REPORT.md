# GRAM · Le plus petit désaccord prend onze symboles

Sur l’alphabet à quatre lettres, aucune coupure admissible avant longueur 11 ne produit deux retours simultanés sans une route commune. Contre-exemple minimal : **0 1 2 0 | 0 1 0 1 2 0 1**. Au dernier 1, le chemin 1→2→0 est soutenu par le fragment direct, le chemin 1→0 par son inverse. Les deux ensembles de soutien sont disjoints. Toutes les longueurs 5 à 10 ont été épuisées modulo renommage des lettres ; tous les cas de longueur 11 n’ont pas été recensés. Ce résultat sépare deux règles de découpage, pas deux scores BTC.

Rejouer : `PYTHONPATH=. python research/trame_parallel/gram_joint_minimum.py`. Deux sorties identiques.
