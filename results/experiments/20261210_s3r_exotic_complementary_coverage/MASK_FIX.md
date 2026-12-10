# Correctif avant ajustement

Le fixture initial a rejeté le masque : une entrée int8 décalée de sept bits donnait −128 au lieu de 128. [Source initial](../../../research/trame_parallel/s3r_exotic_complementary_coverage.py) conservé. La [version vérifiée](../../../research/trame_parallel/s3r_exotic_complementary_coverage_v2.py) convertit l'opérande en entier large avant le décalage. Critères, cohortes et hypothèses inchangés ; aucun modèle n'avait tourné.
