# WORLD — Lecteur séquentiel testé ; le préfixe de la première colonne contient Binance

La fixture contenant chaînes inégales, vide et NA décale correctement le lecteur jusqu’au marqueur de la colonne suivante malgré des lectures artificielles d’au plus trois octets. Quatre fixtures négatives (deux troncatures, longueur invalide, autre type) sont rejetées.

Le vrai fichier fournit la plage exacte de **1 048 576 octets**, empreinte SHA-256 `c2777837bc5c9eda4f4746ccfb412baf58f1bc1c6723a1f2ca57b8537bb825a3`. Après en-têtes XDR vérifiés, **69 903 chaînes complètes** de longueur sept dans cette portion, toutes reconnues comme Binance (comparaison ASCII sans distinction de casse). Ceci est compatible avec une colonne de places groupées ; ce n’est pas encore la validation du nom de colonne, du symbole, de l’horodatage ni de la couverture. Cela ne contredit pas le [saut à pas fixe invalide](../20261212_world_best_bids_source_keys/REPORT.md) sur le fichier global. Les quotes n’ont pas été lues, ni utilisées pour des prévisions.

Reproduire : `python check.py`, [helper HTTP précédent](../20261212_world_best_bids_str_layout/check.py) renommé `previous_input.py`. Prochaine preuve nécessaire : lecture séquentielle du vecteur et des métadonnées restantes, vérification de l’empreinte officielle pour toute copie locale. [Protocole](PROTOCOL.md).
