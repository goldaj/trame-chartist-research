# D1-1200 · Cinq replays après correction de la clôture UTC

[Diagnostic et protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_close_clock_replay.py). L'agrégateur est testé **dans le chemin réellement appelé** : utiliser les heures de clôture 1 h à 00 h, rejeter la journée à laquelle il manque une heure, et ne jamais compter une heure après la clôture. Les cinq scripts d'origine sont conservés à titre de traçabilité ; le correcteur agit seulement dans leur port D1. Cas de D1-1199 : conserver le +1 jour interne sans décaler en plus le contenu. Aucun changement de règle, d'embargo, ou de références.

| Port | Ancien score (invalide) | Score corrigé | Décisions changées vs TWIN |
| --- | ---: | ---: | ---: |
| D1-1191 | 53,250 % | **54,275 %** | 242 |
| D1-1194 | 51,436 % | **53,470 %** | 236 |
| D1-1195 | 53,555 % | **53,343 %** | 314 |
| D1-1198 | 53,674 % | **51,910 %** | 326 |
| D1-1199 | 52,861 % | **51,869 %** | 358 |

- **TWIN reste à 54,521 %**, 1 826 jours : aucun candidat principal ne l'améliore et aucun n'atteint 60 %. Les résultats horaires, ainsi que l'autre agrégateur du témoin nominal Bitstamp/Bitfinex, ne sont pas affectés par ce défaut.
- D1-1198 change de politique (6 → 3) après nouvelle sélection sur les mêmes blocs TRAIN corrigés. D1-1199 a un témoin « âges seuls » à 54,826 % brut, mais ce n'est pas le bras principal et il n'est pas confirmé. Le fait qu'un témoin de contrôle dépasse ponctuellement TWIN ne justifie pas une nouvelle sélection sur MONITOR.
- Rejeux identiques octet pour octet ; [métriques détaillées](metrics.json), données privées et réserve intactes. L'original anticipait de moins de 24 h par rapport au **cutoff interne** attendu dans quatre ports, sans avoir accédé au jour cible, et découpait la journée avec une heure de décalage. Ne plus citer ces anciens scores.
