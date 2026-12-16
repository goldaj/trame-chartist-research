# GRAM — Le découpage ordinal se transfère, pas l’amplitude
Sur **15 625 trajectoires signées** à six points, le découpage fixé à une sortie du canal des trois dernières mesures, ou au franchissement de zéro, préserve tous ses tokens sous trois transformations : cents, asinh, cube signé. La règle à seuil de distance est également invariante en cents, mais sous asinh elle **change au moins un token sur 1 714 suites** (10,97 %) et déplace une frontière sur 150 ; sous le cube, 2 406 et 2 026.

Cela ne signifie pas que l'ordinal reconstruit le mouvement : deux trajectoires de la fixture produisent exactement les mêmes tokens de rang alors que la même distance passe de **2 à 26**. Le bon découpage pour un token « monde » peut donc garder un **bloc ordinal commun** et un **bloc d’amplitude propre à la source**, au lieu de déclarer les échelles interchangeables. Le zéro doit être préservé par la transformation s’il a un sens propre. Les 93 750 contrôles de suffixe passent sans réécriture.

Simulation seulement ; pas de prévision, pas de test de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
