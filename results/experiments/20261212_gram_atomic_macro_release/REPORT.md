# GRAM — Un paquet macro doit émettre un seul token, pas deux états transitoires

**81 combinaisons** et **324 vérifications temporelles ou de permutation**. Après les deux lignes, les deux lectures concordent sur le signe définitif ; leur signe intermédiaire diffère dans **54 cas**. Dans six cas, au moins une des deux lectures produit provisoirement le signe strict opposé à celui d’avant **et** d’après la publication. Un seul paquet n’a pas deux instants observables de cette façon.

Exemple : A=0, B=2 (hausse). L’édition annonce C=1 **et** révise B=0. Si on lit C d’abord, on fabrique un signe de baisse (1<2), avant de retrouver une hausse (1>0). Le codec applique les deux lignes ensemble et conserve le seul contraste publié. La garde stricte exclut l’édition à son timestamp exact tant que l’arrivée n’est pas antérieure à l’origine du score. Le test rejette aussi deux valeurs contradictoires pour la même période dans le même paquet.

Ce contrat ne demande pas de fusionner deux communications effectivement distinctes. Les publications réellement reçues séparément gardent chacune leur horloge. [Protocole](PROTOCOL.md), `node check.js`. Aucun prix ou score ; les proportions de la grille ne décrivent pas la fréquence des révisions réelles.
