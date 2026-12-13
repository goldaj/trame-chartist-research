# Reprise du panel Bitfinex après le deuxième redémarrage du cache

Le journal local a disparu après **129** tentatives. Le point de reprise déjà vérifié à **120** permet de restaurer **51** fenêtres brutes, avec les SHA-256 du manifeste et l’intégrité de l’archive contrôlées. Les neuf validations des lots 41–43 après ce point sont conservées en métadonnées, **sans fichier brut**. Elles ne seront ni imputées, ni retentées, ni comptées comme fenêtres admissibles.

Le lot 44 a repris aux trois dates suivantes et les a validées. État auditable : **132 tentatives, 124 validations historiques, 54 fichiers bruts conservés** (18/17/19). Plafonds de capacité restant atteignables avec toutes les fenêtres futures valides : **118/117/119**, au-dessus du seuil de 100 par année ; les autres strates ne sont pas encore bloquantes. Ici, le plafond est un calcul de couverture de données, pas de performance. Aucun prix, fichier brut ou label n’est publié. Prochain point de reprise à 135 tentatives ; plan, limites d’API et dates inchangés.

[Protocole](PROTOCOL.md) · [Manifestes publics 120](checkpoint_0120.json) et [132](checkpoint_0132.json).