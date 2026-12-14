# VALID — Une meilleure probabilité peut laisser toutes les décisions identiques

Test synthétique, 32 tirages TRAIN et MONITOR indépendants, 4 096 cas MONITOR par tirage. Le score de Brier mesure l'erreur quadratique sur les probabilités (plus bas = meilleur) ; les deux tables sont gelées avant MONITOR.

| Scénario | Brier parent | Brier enfant | Rejets du nul conditionnel (5 %) | Décisions modifiées |
|---|---:|---:|---:|---:|
| Bit inutile dans chaque régime | 0.20975 | 0.20985 | 1/32 | 0 |
| Bit réellement informatif | 0.20979 | 0.19498 | 32/32 | 0 |

Sur le signal, le parent et l’enfant gardent les mêmes directions au seuil 0,5 : précision équilibrée **70.08 %** identique, malgré une baisse de Brier de **0.01481**. Dans le protocole précédent, le témoin correct protégeait contre les faux positifs, mais le score directionnel échouait à voir l’effet injecté ; la métrique probabiliste le retrouve sans changer les prévisions binaires. Les 32 réplications ne calibrent pas les seuils sur séries financières réelles. Toujours rapporter ces deux résultats séparément et garder l’objectif de 60 % directionnels de TRAME.

Gel `3d90305b339af95806f77f632990ea50b885ceaa`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py` (Python + NumPy). Aucune cible BTC lue.
