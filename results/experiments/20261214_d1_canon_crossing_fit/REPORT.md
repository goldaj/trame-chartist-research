# J+1 · Les croisements canoniques émettent, sans gagner contre TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | Jours | TWIN | Matrice canonique | Inventaire trié | Signe précédent | Borne basse canonique − TWIN |
|---|---:|---:|---:|---:|---:|---:|---:|
| long (720 émissions) | 2020 | 366 | 56.696 % | 54.925 % | 56.696 % | 55.308 % | -3.749 pt |
| long (720 émissions) | 2021 | 364 | 55.838 % | 54.996 % | 55.838 % | 53.640 % | -1.677 pt |
| near (263 émissions) | 2021 | 364 | 55.838 % | 55.301 % | 52.785 % | 55.826 % | -1.111 pt |

Le bras canonique émet sur 264 puis 237 origines, contre une et zéro pour le strict. Seules 38 et 35 polarités canoniques sont non nulles, dont 15 et 16 s’opposent au témoin à même front. Avec le TRAIN long, huit décisions changent en 2020 (1 correction, 7 dégradations) et cinq en 2021 (1 correction, 4 dégradations). L’inventaire trié ne change aucune direction avec ce réglage long. Aucun gain robuste malgré une meilleure couverture. Les produits encodent des observations discrètes ; ils ne retracent pas les swaps entre clôtures.

Précontrôle minuit UTC passé ; le code final vérifie de plus les deux BA TWIN de référence, pour détecter un seuil remplacé accidentellement. Réexécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES TWIN.npz`. Aucun prix ou cas unitaire, aucun ordre ni réserve.
