# WORLD · Produit des rangs ou des probabilités

Remplacer le produit des probabilités par le produit inverse des rangs marginaux laisse le premier choix identique mais dégrade la liste de 20 :

| Corpus | Produit probabilités | Produit rangs | Nouveaux succès / succès perdus |
|---|---:|---:|---:|
| H+1 (6 599) | 1 550 (23,49 %) | 944 (14,31 %) | 61 / 667 |
| J+1 (274) | 64 (23,36 %) | 37 (13,50 %) | 1 / 28 |
| Annonces, H+1/J+1 (17 chacun) | 0 / 0 | 0 / 0 | — |
| Annonces avec macro fournie après coup | 3 / 2 | 3 / 1 | — |

Le classement ordinal efface la différence entre un rang 2 proche du rang 1 et un rang 2 très loin : ce témoin n’est pas un remplacement utile. Les nouveaux succès n’indiquent pas un gain net. L'absence de gain ne tranche pas les dépendances entre actifs ni l'intérêt d'un modèle conjoint réellement entraîné hors du lot de test. Aucune conclusion de direction BTC. Deux sorties identiques sans fit, réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_rank_product.py experiments-local/worldhour928/first/private.npz experiments-local/worldtoken839/first/private.npz`.
