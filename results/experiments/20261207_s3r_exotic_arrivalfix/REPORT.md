# H1-391 ARRIVALFIX — une heure d'écart selon la convention de confirmation

[Protocole](../../../research/s3r_exotic/PROTOCOL_391_ARRIVALFIX.md) · [Code](../../../research/token_grammar/arrivalfix_h1.py) · [Mesures](metrics.json)

Dans trois tranches ([KIT 1](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/KIT_monitor1.csv#L187953-L187967), [KIT 2](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/KIT_monitor2.csv#L189476-L189491), [ZMQ](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/0xb10c_memo-old.csv#L27620-L27633)), les huit hashes sont identiques. Sept recoupent la page d'en-têtes archivée. Dispersion maximale entre observateurs de 590 ms sur cet échantillon. Bloc 630 000 : observé **19:24:23.988–19:24:24.000 UTC**, environ 41 secondes après l'heure déclarée dans l'en-tête.

| Convention, marge d'une heure | Dernier bloc requis | Première origine H1 |
|---|---:|---:|
| Six confirmations en incluant 630 000 | 630 005 | **22:00 UTC** |
| Six successeurs du 630 000 | 630 006 | **23:00 UTC** |

Les heures H1 arrondies concordent avec les en-têtes pour chaque convention. L'ancre 2016, dont les heures avaient été relevées séparément ([tranche KIT](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/KIT_monitor1.csv#L369548-L369575)), donne toujours 04:00 UTC avec six successeurs et marge. L'erreur potentielle ici est la définition de profondeur, pas l'arrondi du délai des observateurs. Les sources ne mesurent pas une arrivée mondiale. Pas d'audit de continuité 2017–21 ni de gain BTC, deux calculs identiques et réserve fermée.
