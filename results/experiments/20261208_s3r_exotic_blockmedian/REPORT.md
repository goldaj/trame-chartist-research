# H1-491 BLOCKMEDIAN — vérifier ce que représente le temps médian
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_exotic/blockmedian_h1.py) · [Agrégats](metrics.json)

Trois réponses [Esplora](https://github.com/Blockstream/esplora/blob/master/API.md#get-blocksstart_height) contiennent les 30 blocs de 419985 à 420014, avec 29 liens vérifiés. Pour les 20 hauteurs disposant d'un préfixe de onze blocs, **20/20** temps médians correspondent à la médiane des onze timestamps d'en-tête finissant à la hauteur considérée.

| Horloge d’archive | Bloc 420 000, 9 juillet 2016 UTC | Hauteur +6 | Durée selon l'horloge |
|---|---:|---:|---:|
| Horodatage d’en-tête | 16:46:13 | 18:12:52 | 86 min 39 s |
| Temps médian | 16:07:18 | 16:46:27 | 39 min 09 s |

Les deux horloges sont croissantes sur cet extrait. Le temps médian décrit une statistique de la chaîne et non un événement de réception ; l’écart au bloc +6 dépasse une heure. Avec [l'extrait de 2020](../20261208_s3r_d1_halvingwindow/REPORT.md), deux halvings ont un contrôle de provenance, pas assez pour valider un effet directionnel. Pas de jointure BTC, de fit ni d'accès à la réserve.

Rejouer `python research/s3r_exotic/blockmedian_h1.py --fetch` puis sans `--fetch`. Deux analyses exactes ; SHA-256 `9d367c15e4fdcb4da9434639ee5e5d1756346beac9abab0d4dfcc290d66e6d2a`.
