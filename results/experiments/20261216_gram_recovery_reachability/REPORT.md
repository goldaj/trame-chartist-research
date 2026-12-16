# GRAM · Calculer les dates de coupure possibles sur 60 pas

L’automate d’atteignabilité reproduit exactement les ensembles d’issues des **14 936 groupes d’observations** issus des 15 625 chemins de six pas, pour les dix paires de lectures possibles. Il regroupe les chemins qui ont le même état : dernier niveau, extrêmes effectivement atteints, état du repli/rebond et date de première coupure si acquise.

Dans un cas à 60 pas avec départ et fin à zéro, extrêmes −6 et +6, pas bornés à deux, le calcul parcourt **81 542 états cumulés** plutôt que tous les (5^60) préfixes de longueur 60 avant contraintes. Une première coupure est certaine, mais **chacun des 57 pas de 2 à 58** est compatible. Lire zéro aux pas 20 et 40 réduit les états parcourus à **75 360** sans éliminer aucune des 57 dates dans ce cas. L’information utile est « coupure certaine, date ambiguë » ; elle ne se résume ni à l’absence ni à une date devinée.

C’est un moyen de produire ce token et son ensemble d’issues sur une grille finie, sous hypothèse de pas bornés, pas un score de marché. [Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats](results.json), commande `node check.js`.
