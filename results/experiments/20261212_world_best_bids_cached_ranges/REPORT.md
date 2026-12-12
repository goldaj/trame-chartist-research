# WORLD — Quatre plages exactes de l’archive de cotations en cache

**134 217 728 / 533 936 591 octets (25,14 %)** : quatre plages HTTP 206 de 32 Mio, jointives. Le premier Mio correspond exactement au probe antérieur. La cinquième a atteint le plafond du cycle après 22 Mio reçus ; elle n’est ni gardée ni comptée. SHA-256 des plages dans l’ordre :

1. `b89e8dd7ef7307e7b2336ed93cdfd8edb0988a1befe4b25fbc92d7c5639d0985`
2. `c5869e0a4c7cf50b527edc93ebcd7b014f2d7b6979d1a8172701e3ad4b6e7d16`
3. `aa2c3e814599435e22b7a81eb160625c4085231dfd3dbd61b21087c74df8ed6d`
4. `f3f8e26c00d71f4f190c761b7460e8d2263412fda7b975399df5be7a9df7063d`

Il manque la suite et l’empreinte officielle complète. Aucun prix lu, aucun score. Reprendre à l’octet 134 217 728 seulement si les plages locales sont présentes, sinon vérifier le stockage avant de recommencer. Commande `timeout 50 python -u check.py`, [helper HTTP précédent](../20261212_world_best_bids_str_layout/check.py) renommé `previous_input.py`. [Protocole](PROTOCOL.md).
