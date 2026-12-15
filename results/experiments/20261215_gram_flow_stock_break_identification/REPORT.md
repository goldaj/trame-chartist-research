# GRAM : une couche de révision peut invalider un certificat de flux

Dans une fixture de 63 couples économiques, variation du stock = flux + rupture. Le signe brut du stock se trompe dans 18 cas. Avec une rupture bornée à ±3, on peut certifier le signe du flux dans 20 cas sans erreur (et laisser le reste indéterminé) ; un drapeau **fourni par la source**, rupture présente ou non, permet 27 certificats.

On décale ensuite le vieux stock de +1 ou −1 comme si on mélangeait deux éditions, soit 126 cas. Garder la borne ±3 donne **deux faux certificats sur 40 déclarés certains**. Exemple : flux zéro, rupture −3 et révision +1 de l’ancien stock, différence affichée −4. La borne ±3 indique à tort un flux négatif. En élargissant la borne de nuisance à **±4**, on retrouve 26 certificats corrects et aucun faux. Cette perte de couverture est le prix d’une affirmation défendable ; l’idéal reste de séparer les versions ou de lire le flux publié.

L’[audit G.19](../20261215_world_g19_flow_stock_vintages/REPORT.md) montre pourquoi conserver version, stock et flux dans des champs différents. La vraie série ne fournit pas les bornes du jouet : ne pas appliquer ±4 aux chiffres de crédit. Un changement de stock peut par ailleurs répondre à une question distincte. Aucune prévision ou performance de marché.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [métriques](metrics.json). Réserve fermée.
