# Comparer les coupures sans confondre leur effet avec la durée

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. Ce témoin coupe avec la probabilité d’une coupure à l’âge courant apprise sur TRAIN, mais ignore ce que disent les marchés. Les trous gardent leur effet réel. Une phrase interrompue compte dans les âges qu’elle a atteints, sans être considérée comme terminée. Dans la fixture, le taux de coupure à l’âge 2 est **4/8 = 50 %**, pas **4/7 = 57,14 %** calculé en jetant le fragment censuré.

**2 304 comparaisons de préfixes** pour 256 masques valide/trou : aucun changement rétroactif. Changer les valeurs à masque constant ne modifie aucun jeton de coupure du témoin. Avec une autre graine mais la même loi, **96 des 256** masques reçoivent des limites différentes. Le témoin rapproche une distribution, pas les longueurs au cas par cas ; la distribution réelle devra être publiée sur MONITOR, sans recalibrer ce dernier.

Prêt comme contrôle de cadence pour un pilote sur BTC/ETH/PAXG, en conservant les mêmes lettres d’entrée et les mêmes cas. Une autre graine n’est pas une autre grammaire. Aucun marché, label ou score dans cette fixture.