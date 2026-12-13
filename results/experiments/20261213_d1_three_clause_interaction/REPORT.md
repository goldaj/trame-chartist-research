# D1 : l'interaction entre trois fragments ne bat pas les paires

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/`, puis `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Fixtures horodatage, parité, mutation des labels TEST et repli passées.

| Bras sur 1 826 jours (1 706 ajustables) | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Trois clauses et leurs couples | 54,267 % | 0,248153 | 175 / 175 |
| Ajout du produit triple résiduel | 53,971 % | 0,248240 | 169 / 174 |
| Ajout avec première clause décalée de 7 j | 53,886 % | 0,248300 | 174 / 181 |

Le décalage modifie le produit sur **839** jours ajustables (49,18 %), sans série de clauses constamment neutre. Le vrai triple perd −0,550 pt contre TWIN (IC95 mensuel [−2,558 ; +1,473]), −0,297 pt contre les couples seuls (IC [−1,263 ; +0,626]) et gagne +0,085 pt face au retard (IC [−0,660 ; +0,823]). La projection TRAIN retire la composante linéaire déjà représentée dans chaque triple ; elle ne garantit pas la conservation de toutes les dépendances dans le témoin. Le [contrôle positif synthétique](../20261213_gram_triple_parity_positive/REPORT.md) prouve que le modèle peut détecter une interaction pure, pas que les trois clauses de marché choisies en contiennent une. Aucune promotion ni retuning. Réserve fermée.
