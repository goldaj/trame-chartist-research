# GRAM — Une clôture peut être possible sans être certaine

Sur **729 patrons** synthétiques (4 096 résolutions), le certificat de volume produit **666 frontières** : exactement le préfixe commun donné par l'énumération, sans frontière erronée ni omission. La règle ponctuelle qui prend toujours le volume bas produit 1 463 frontières, dont **797 (54,48 %)** ne sont pas communes à toutes les résolutions. Elles ne sont pas pour autant impossibles : la règle ponctuelle décrit un des mondes admissibles.

Pour un segment d'ouverture certifiée, le seuil dépend de volumes antérieurs, et la masse qu’il faut cumuler dépend d'autres heures. Dans cette fixture indépendante, on peut donc vérifier le premier franchissement possible (volume haut, seuil bas) et le premier inévitable (volume bas, seuil haut). S'ils diffèrent, le segment reste indéterminé. Les heures futures ne sont pas nécessaires pour affirmer une frontière certifiée à date.

Ce contrôle ne fournit **aucune borne réelle** d'erreur horaire et ne couvre pas des contraintes liant les volumes entre eux. Verrou d’entrée seulement, ni abstention du prédicteur ni changement de cible. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
