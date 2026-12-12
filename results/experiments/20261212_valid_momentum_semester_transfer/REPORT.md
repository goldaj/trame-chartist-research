# Le gain local du momentum ne se maintient pas sur cinq ans

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et semestres](METRICS.json). La correction à 179 cibles d’entraînement reproduit exactement le résultat du second semestre 2021. Elle est désormais évaluée sur toutes les dates de TWIN, en recalant chaque semestre uniquement sur ses cibles précédentes. Le témoin fixe utilise le même décodage, ajusté une seule fois avant 2017.

| Périmètre | TWIN | Fenêtre de 179 jours | Témoin fixe pré-2017 |
|---|---:|---:|---:|
| 2017–21 par date cible (1 826 jours) | 54,521 % | 54,622 % | 54,461 % |
| Origines avant 2021 (1 462 jours) | 54,204 % | 54,466 % | 54,192 % |
| Origines juillet–décembre 2021 (183 jours) | 54,809 % | 56,388 % | 55,335 % |

Sur toute la période, le momentum court répare **72** décisions et en dégrade **72** : **+0,101 point** de précision équilibrée, bande exploratoire mensuelle **−1,197 à +1,396**. Brier 0,247486 contre 0,247736 TWIN, sans inférence confirmatoire. Il domine strictement TWIN sur cinq des dix semestres complets, fait égalité sur un et perd sur quatre. Le score local du premier semestre 2020, **60,424 %** contre **58,111 %** sur **182 jours**, est un sous-groupe descriptif, non indépendant et sans gain global établi ; ce n’est pas l’atteinte du seuil. Ne pas sélectionner après coup les semestres gagnants ni réajuster l’ablation 2021.

Même historique épinglé, horloge et cibles que [TWIN](../20261212_valid_twin_reference_replay/REPORT.md). Copier son `check.py` sous `twin_input.py` à côté du présent script puis exécuter `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis le cache. Aucun prix, poids, prévision par cas, ordre ou accès à la réserve.
