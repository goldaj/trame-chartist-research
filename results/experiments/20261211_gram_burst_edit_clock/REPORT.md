# GRAM — la clôture stricte sans transition est impossible

0 clôture sur 1 024 mots binaires. Ce n'est pas un manque d'exemples : sur une extension d'un symbole, chacune des deux distances de chaque étalon ne peut augmenter que de zéro ou un. L'écart entre étalons change d'au plus une unité pour chacune des distances. Partant d'un accord strict, aucun écart ne peut changer de signe strict au pas suivant. Il faut traverser une égalité. De plus à nombre d'erreurs par étalon fixé, le signe opposé des rafales est fixé sur une clôture : le bon contrôle compare présence/absence de la frontière, pas deux orientations contraires.

Cette version est rejetée avant marché. La piste distincte mémorise le dernier accord et permet un état intermédiaire neutre. [Protocole](PROTOCOL.md) · [Mesures](metrics.json).
