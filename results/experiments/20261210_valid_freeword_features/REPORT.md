# VALID — que reste-t-il du mot quand la pile est vide ?

Le modèle encode la durée, la moyenne des signes, leur proportion positive et la proportion neutre. Mais **les deux clôtures impliquent un bilan de signes nul** ; la proportion positive est donc exactement `(1 − proportion neutre) / 2`. Les fréquences de la fenêtre complète sont les mêmes. Une fois la clôture émise, seuls **l'âge** et la **part des neutres** peuvent distinguer ces deux représentations.

| Horizon | Clôtures appariées | Vecteurs identiques | Frontières retardées | Part des neutres différente |
|---|---:|---:|---:|---:|
| H+1 | 3 730 | 3 572 (95,76 %) | 158 | 68 |
| J+1 | 150 | 144 (96,00 %) | 6 | 1 |

Cela éclaire pourquoi à J+1 le modèle à pile et son témoin choisissent les mêmes directions, sans démontrer que l'ordre ne sert jamais. Pour un prochain essai, il faudrait encoder un véritable invariant du parcours **avant** que la pile vide perde l'ordre, par exemple la profondeur maximale ou les transitions d'empilement, avec témoin de même durée et de même activité. Ne pas traiter les minutes comme de nouvelles étiquettes quotidiennes.

Aucun nouvel ajustement ; manifestes M1 épinglées, deux exécutions identiques, réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_freeword_features.py`.
