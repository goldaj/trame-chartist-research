# D1-406 HALVINGWINDOW — deux horloges autour du bloc 630 000
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/halvingwindow_d1.py) · [Agrégats](metrics.json)

La [route Esplora de dix blocs](https://github.com/Blockstream/esplora/blob/master/API.md#get-blocksstart_height) a répondu pour [630004](https://blockstream.info/api/blocks/630004) et [630014](https://blockstream.info/api/blocks/630014). Les 20 hauteurs et 19 liens entre blocs concordent. Les deux horloges sont croissantes sur ce lot, mais positionnent différemment les mêmes blocs.

| Horloge d’archive | Bloc 630 000, 11 mai 2020 UTC | Hauteur +6 | Durée selon l'horloge |
|---|---:|---:|---:|
| Horodatage d’en-tête | 19:23:43 | 21:06:43 | 103 min |
| Temps médian | 18:28:39 | 20:02:50 | 94 min 11 s |

L'écart de 55 min 04 s au halving rend une jointure horaire différente selon le choix. Ni l'une ni l'autre horloge ne prouve quand un observateur a vu la nouvelle hauteur ; ne pas les substituer à une heure de réception. La fenêtre documente une méthode d'accès pour un échantillon, pas une preuve de prévisibilité du BTC. Aucun fit ni jointure, réserve fermée.

Rejouer `python research/s3r_d1/halvingwindow_d1.py --fetch` puis sans `--fetch`. Deux analyses exactes ; SHA-256 `4872aa77adfa94fd2fcd1b70d0248067b64b04f1249a7290265dcc0260776304`.
