# Le dernier motif visible peut rendre la réparation impossible

Sur **65 536** mots, 46 656 possèdent au moins un motif ordinal 132, mais **4 586 (7,00 %)** ferment quand aucune suppression unique ne retire tous les motifs alors qu’aucun triplet adjacent ne présente le défaut. La fermeture se produit à 6, 7 ou 8 lettres.

La présence de deux occurrences disjointes suffit, mais ce n’est pas nécessaire : **220 fermetures** n’en ont pas encore. Pour `(0,3,0,2,0,1)`, les motifs non adjacents ont pour indices 1-based `(1,2,4)`, `(1,2,6)`, `(1,4,6)` et `(3,4,6)`. Leur intersection est vide, mais aucun couple n’est disjoint. C’est la séparation recherchée devant le témoin plus simple. Vérifier en supprimant réellement chaque position avant le rejeu marché. Aucun score BTC.