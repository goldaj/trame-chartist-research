# GRAM — Fermer un token monde avant le dernier capteur, sans remplir les trous

Trois familles pèsent chacune un tiers du monde, même si elles ont respectivement trois, deux et un capteurs. Le token reste **ouvert** tant que les valeurs manquantes pourraient changer son étiquette. C’est différent de « neutre ».

Sur **4 374** ordres de réception synthétiques (729 mondes × 6 rotations), la fermeture est possible dès quatre lectures dans **513 cas (11,73 %)** et avant la dernière lecture dans **2 073 cas (47,39 %)**, sans erreur contre l’étiquette finale. La moyenne est **5,40 lectures**, contre 6 si on attend toujours. Remplir les absences par zéro après cinq lectures donne au contraire **790 erreurs (18,06 %)**, dont 512 faux neutres et 278 fausses directions. Les complétions exhaustives vérifient chaque certificat.

À réception complète, donner plutôt le même poids à chacun des six capteurs change l’étiquette dans **160/729 mondes (21,95 %)**. Le choix de pondération est donc une hypothèse substantielle, pas un détail. Ces chiffres supposent des lectures bornées, des poids fixés avant réception et aucune révision du même instant ; ils ne mesurent ni la fréquence sur marché ni la direction du BTC. Rejeu : `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
