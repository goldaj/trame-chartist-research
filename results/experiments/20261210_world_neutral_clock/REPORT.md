# WORLD — recalage du neutre or : le taux historique ne se transfère pas

À H+1, on ne trouve que **7 neutres sur 2 164 nouveaux blocs or avant juillet 2021** (0,32 %), puis **585 neutres sur 4 416 origines** (13,25 % de toutes les heures) sur juillet–décembre. Un recalage appris uniquement avant le changement baisse donc la masse au lieu de la relever : 20,09 cas neutres attendus avec le recalage global, 21,50 avec l’horloge week-end, contre 83,42 sans correction. Les deux variantes dégradent le Brier du neutre et la perte du bloc (4,345 et 4,330 bits contre 4,086). Top 20 complet : **923 contre 926**. À J+1, zéro neutre avant la coupure sur 89 blocs, six ensuite ; top 20 inchangé à 42 sur 184, calibration dégradée. Aucun signal directionnel testé.

Ce contrôle n’infirme pas toute calibration du neutre : **il faut d’abord expliquer le saut de couverture ou de comportement**. Distinguer une suite de vrais mouvements nuls, l’arrondi ou le classement en trits autour de zéro et un régime lié à une source ou à une plage horaire. Ne pas utiliser la fréquence de juillet–décembre pour reparamétrer et la présenter comme test indépendant.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/8c675fac76f91cd71487985d556d23cc08908d74), deux sorties identiques, chronologie et réserve préservées.
