# Correctif avant relecture

La première exécution a reproduit la couverture attendue, puis la sérialisation JSON a échoué sur des indices NumPy. Le [source initial](../../../research/trame_parallel/s3r_exotic_misere_mixed_paths.py) reste gelé ; la [version de relecture](../../../research/trame_parallel/s3r_exotic_misere_mixed_paths_v2.py) ne change que les deux conversions de type à la sortie, sans changer l'algorithme ni les règles. Aucun fit ni score consulté.
