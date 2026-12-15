# GRAM — Les retours tardifs changent la notion de « récent »

Dans une boucle « prédire → noter → apprendre », une réponse tardive est disponible dès réception, mais sa récence dépend de l’horloge choisie. Avec la même règle et exactement les mêmes étiquettes déjà reçues, traiter la dernière réception comme le dernier mouvement ou relire ces éléments dans l’ordre des bougies n’aboutit pas au même état.

| Réceptions consommées | États différents | Signe de l’état différent |
|---:|---:|---:|
| 1 | 0/384 | 0/384 |
| 2 | 96/384 | 96/384 |
| 3 | 192/384 | 128/384 |
| 4 | 264/384 | 144/384 |
| Tous les points | 552/1 536 | 368/1 536 |

Au bout des quatre réceptions, les deux systèmes ont les quatre mêmes réponses et le signe diffère encore dans 37,50 % des cas simulés. Le témoin commutatif ne diffère jamais et les 64 points reçus dans l’ordre d’origine coïncident. Changer les valeurs encore inconnues ne modifie aucun des états. Les 1 536 points sont des états de fixture, pas des observations de marché indépendantes.

**Conséquence pour un pilote retardé :** déclarer explicitement si une transition suit les arrivées ou la chronologie de marché parmi les labels connus. La seconde variante ne doit pas recoudre deux voisins en ignorant l’étiquette d’une bougie manquante si la grammaire requiert la contiguïté. Journaliser les deux horloges, conserver les prévisions déjà émises et geler une convention pour les trous. Un bras à somme ou comptage, indépendant de l’ordre, permet d’isoler ce mécanisme. Ici aucun modèle n’a fait de prévision, aucun score BTC ni choix d’horloge pour H+1/J+1 n’en découle.

[Protocole avant mesure](PROTOCOL.md) · [Agrégats](metrics.json) · `node check.js`.
