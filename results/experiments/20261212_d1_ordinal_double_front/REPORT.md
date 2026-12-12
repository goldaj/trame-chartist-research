# J+1 : deux demi-journées, deux fronts ordinaux

[Protocole gelé](PROTOCOL.md) · [Code](check.py). Les deux moitiés d’un jour BTC Bitstamp clôturé donnent l’âge du premier couple de triplets opposés disjoints, ou un état absent. Aucun label, modèle ni score. Toutes les lignes de la réserve sont exclues.

| Clôtures UTC | Jours | Deux fronts atteints | Diffère du témoin à indices partagés | Diffère du témoin à ordre permuté |
|---|---:|---:|---:|---:|
| 2017 | 365 | 88,77 % | 52,33 % | 93,42 % |
| 2018 | 365 | 93,42 % | 63,84 % | 93,70 % |
| 2019 | 365 | 90,96 % | 61,64 % | 91,78 % |
| 2020 | 366 | 89,62 % | 53,83 % | 91,80 % |
| 2021 | 365 | 89,32 % | 52,88 % | 93,70 % |
| Ensemble | 1 826 | 90,42 % | 56,90 % | 92,88 % |

Il manque le front de la première moitié dans 99 cas, celui de la seconde dans 80, les deux dans 4. Le candidat encode 64 signatures distinctes, contre 81 pour le témoin partagé et 31 pour la permutation. Les deux contrastes franchissent le seuil structurel préfixé de 10 %. Attention : le témoin permuté change fortement la distribution des codes. Pour mesurer un apport directionnel, il faudra aussi un témoin apparié sur la couverture et l’âge, entraîné exclusivement sur TRAIN, ainsi qu’une comparaison à TWIN sur les mêmes jours. Ne pas interpréter le taux de distinction comme un signal.

Rejeu cloud : `flock -n d1-cycle.lock timeout 60s env PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Le précontrôle UTC indépendant et 5 040 permutations synthétiques du comparateur exhaustif passent. Empreinte SHA-256 du cache borné : `bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3`. Aucune donnée individuelle publiée.
