# H1-548 RETARGETARRIVAL — observabilité d’une frontière réseau

Les 14 hashes concordent entre l’[archive d’arrivées](https://github.com/bitcoin-data/block-arrival-times) du nœud 0xb10c et deux [réponses Esplora](https://github.com/Blockstream/esplora/blob/master/API.md) identiques aux empreintes H1-543. Les 14 différences observateur − en-tête vont de **3 à 47 secondes** ; elles ne mesurent pas la latence réseau seule. Les deux autres frontières 2021 sont hors de ce cache.

- Hauteur 628992 : premier bloc vu le 5 mai 2020 à 04:05:38 UTC, sixième successeur à 04:40:44.
- Hauteur 631008 : le 20 mai 2020 à 02:07:08 et 04:04:48 UTC, respectivement.
- La règle de six successeurs et une heure de garde mène à l’origine **06:00 UTC pour les deux dates**. Dans ces deux cas seulement, l’emploi des en-têtes aurait donné la même bougie. Cela ne transforme pas les en-têtes en heures de réception, ni deux événements en échantillon de prévision.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/retargetarrival_h1.py). Rejouer `python research/token_grammar/retargetarrival_h1.py exotic548/private exotic548/a` et dossier `b`, fichiers identiques, sans appel réseau au rejeu. Aucun ajustement, aucune réserve ouverte ni ordre. Suite utile : corpus d’événements multiples attestés et effet distinct de la phase de halving, pas d’ajustement des deux épisodes.
