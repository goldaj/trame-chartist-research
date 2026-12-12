# Sensibilité du taux maximal SOMA

[Protocole](PROTOCOL.md) · [Code](check.py) · [provenance et contrôle d’horloge](../20261212_world_nyfed_auction_clock/REPORT.md). Les deux SHA-256 sont vérifiés par le script. Réexécution : `python check.py <répertoire des deux réponses publiques épinglées>`.

Six éditions admissibles avec du rationnement. Élargir la zone du taux maximal de 0 à 0,1 point de base modifie **1/6** parts et **1/6** décisions à 50 %. À 0,5 point de base, aucun basculement supplémentaire, même si le nombre de titres inclus augmente. Le 3 juin 2021 passe de **8,716 %** du nominal non servi (taux maximal exact) à **100 %** (zone haute de 0,1 point de base). Sur les cinq autres jours, les catégories 0 % (trois) et 100 % (deux) restent stables. Un résultat étroit peut donc être sensible à un très petit rapprochement des taux. Les marges ne sont ni un modèle d'arrondi de la Fed ni des seuils optimisés : conserver les trois bras préspécifiés et un état de désaccord dans tout futur test, plutôt que choisir le meilleur après coup.

Aucune prévision, aucun score BTC, aucun accès à la réserve 2022–26.
