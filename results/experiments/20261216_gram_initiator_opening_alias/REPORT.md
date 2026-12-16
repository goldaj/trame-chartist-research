# GRAM · Le côté initiateur et l’intérêt ouvert ne suffisent pas à reconnaître les ouvertures

Sur 4 096 suites fictives de quatre échanges unitaires d’une option, le signe du flux **d’ouvertures initiées** est certain seulement si toutes les suites compatibles donnent le même signe, neutre compris.

| Information conservée | Cas certifiés | Cas compatibles avec les deux signes opposés |
|---|---:|---:|
| Côté initiateur | 0 | 3 584 |
| Côté initiateur + variation d’OI du bloc | 280 (6,84 %) | 3 268 |
| Côté initiateur + variations d’OI triées dans le bloc | 476 (11,62 %) | 3 028 |
| Côté initiateur + variation d’OI de chaque échange dans l’ordre | 1 120 (27,34 %) | 1 344 |
| Statut d’ouverture de l’initiateur donné | 4 096 | 0 |

À OI inchangé, un acheteur initiateur peut ouvrir un long pendant qu’un vendeur ferme un long, ou fermer un short pendant qu’un vendeur ouvre un short. Même avec l’ordre des observations, ces cas restent indiscernables sans le statut d’ouverture. L’ordre ajoute 644 certificats au témoin à inventaire égal, sans modifier ceux déjà établis ni imposer un signe aux autres. Les 4 096 comparaisons de préfixe et les contrôles d’inclusion passent.

Cette construction ne mesure ni exposition directionnelle agrégée, ni fréquence des configurations en marché réel. Une source qui donne seulement les volumes et l’OI relève d’un token d’activité, pas d’une attribution systématique des ouvertures. Aucun score, aucune donnée de marché ou de réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
