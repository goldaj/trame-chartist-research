# BTC J+1 : mèches hautes et basses autour de la clôture précédente

Test exploratoire gelé par [protocole](PROTOCOL.md) au commit `02569d6c090e295c5893078d9629e6023468eea3`. La fixture de minuit UTC passe sur les trois dates, dont les deux changements d’heure américains. Les 731 labels MONITOR ont été contrôlés indépendamment, TRAIN 1 092 journées. Seules les bougies achevées avant l’origine entrent en jeu.

| Bras | Total | 2020 | 2021 | Corrections / dégradations de TWIN |
|---|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — |
| Contrôle statique | 50,804 % | 50,884 % | 50,622 % | 106 / 129 |
| Mèches sans orientation | 50,899 % | 49,311 % | 52,334 % | 109 / 133 |
| Mèches signées | 50,224 % | 48,837 % | 51,705 % | 111 / 139 |

La grammaire signée perd 6,092 points face à TWIN, et 0,674 face au témoin sans côté. La version sans orientation ne fait pas mieux que TWIN non plus. Le résultat ne généralise pas à tous les signaux OHLC. Aucune promotion, aucun prix ou décision individuelle republié, aucun accès à la réserve. Reproduction : valider la fixture UTC puis `python run.py ROOT BANK` avec les entrées dont les hashes figurent dans `aggregate.json`.
