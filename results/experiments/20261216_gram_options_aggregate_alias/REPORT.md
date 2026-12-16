# GRAM · Le volume call/put ne révèle pas de quel côté l’intérêt ouvert bouge

| Champs observés, 46 656 suites d’options fictives | Signe du volume call−put certain | Signe de la variation d’OI call−put certain |
|---|---:|---:|
| Volume total seulement | 0 | 0 |
| Volume et variation d’OI globaux | 0 | 0 |
| Volumes call/put et variation d’OI globale | 46 656 | 3 790 (8,12 %) |
| Volumes et variation d’OI par type | 46 656 | 46 656 |

Exemple : quatre calls et deux puts, intérêt ouvert total **−3 contrats**. Le total est le même si l’OI call baisse de 4 et l’OI put monte de 1, ou si le call baisse de 1 et le put baisse de 2. La différence de variation call−put passe pourtant de **−5** à **+1**. Dans la fixture, ces orientations opposées restent compatibles avec la même signature pour **39 446/46 656** suites. Ces pourcentages dépendent du catalogue d’ordres fictifs et ne sont pas des taux historiques.

Pour une source comme [les archives CME candidates](../20261216_world_cme_options_archive_probe/REPORT.md), un total de volumes permet une mesure d’activité, pas un biais directionnel construit. Même le split call/put n’indique pas de quel côté une position s’est ouverte, qui a initié la transaction, ni si les produits négociés servent à couvrir ou initier une exposition. Conserver les types et la méthode de comptage avant tout token visant la direction ; aucun score de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
