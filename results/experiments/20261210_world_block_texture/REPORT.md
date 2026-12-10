# WORLD · La texture des arrivées de blocs n’aide pas à prévoir le débit suivant
Sur **2 999** heures appariées (3 792 TRAIN), les quatre décodeurs choisissent toujours la classe **4 à 7** blocs, d'où les mêmes **1 750** cas exacts (58,35 %). En revanche, leurs probabilités diffèrent :

| Contexte | Perte du prochain débit, bits |
|---|---:|
| Fréquences de TRAIN | 1,36925 |
| Nombre courant et âge de la dernière disponibilité | 1,37071 |
| + texture des intervalles internes | 1,37177 |
| + texture retardée d'une heure | 1,37355 |

Sur ce lot les fréquences seules donnent la perte la plus faible ; aucun gain de ce champ n'est établi. 58,35 % est la fréquence de la classe majoritaire dans cette cohorte, pas un score directionnel, ni l'objectif de 60 % TRAME. Les heures retenues ont au moins trois arrivées déjà admissibles chacune sur les deux fenêtres passées, sans seuil sur le nombre futur. Les arrivées sont celles observées dans un seul journal, admises après le sixième successeur +1 h, pas des vitesses de calcul ou une observation du mempool.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_block_texture.py) · [Agrégats](metrics.json). Fixtures validées, deux relectures identiques. Pour reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_block_texture.py`, journal WORLD­BLOCK H1-906 au chemin déjà épinglé. Aucun prix, aucune direction BTC, aucune réserve.
