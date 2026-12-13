# D1 : les collisions rythmiques exactes touchent cinq jours

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/`, puis avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1` exécuter `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Horloge UTC, fixture homométrique, série plate et changement d’échelle vérifiés. Les modules logarithmiques sont arrondis à la 14e décimale avant le départage stable et les 1 826 fenêtres passent.

| Signature des paires (durée exacte conservée) | Classes où le triplet varie | Jours concernés | Masse équilibrée | Erreurs TWIN | Plafond si toutes ces erreurs seules sont réparées |
|---|---:|---:|---:|---:|---:|
| Écarts exacts | 2/3 160 | 5 | 0,271 % | 4 | 54,741 % |
| Écarts binés par deux | 256/2 371 | 449 | 24,646 % | 212 | 66,089 % |

**Conclusion :** limiter les corrections aux collisions strictes ne peut pas suffire pour atteindre 60 % dans ce lot. En quantifiant par deux, la couverture ouvre mathématiquement une possibilité, mais ne sélectionne pas mieux que le hasard les jours où TWIN se trompe : les erreurs représentent environ **46,94 %** de la masse équilibrée correspondante. Inverser toutes ces prédictions donnerait environ **53,013 %**, sous TWIN 54,521 %. Le plafond 66,089 % suppose de connaître les erreurs à l’avance, pas de les avoir apprises. Ne tester un discriminateur causal dans ces classes que contre un témoin préservant paires binées et durée, avec validation chronologique et pas de sélection de bin. Aucun nouvel ajustement, aucune réserve.
