# GRAM — Une horloge de volume peut changer de cadence sans réécrire les segments clos

Sur **2 187 chemins**, choisir le seuil à l’ouverture en regardant les deux volumes précédents change les frontières sur **1 136 chemins (51,94 %)** par rapport au seuil fixe. Aucune des 1 092 extensions de préfixes distincts ne change ce qui était déjà clos avec les deux règles causales. Le témoin qui divise le volume final à l'avance change au contraire le passé pour **672 préfixes**.

| Découpage | Segments clos | Durées observées | Dépassement moyen par segment |
|---|---:|---:|---:|
| Seuil fixe | 5 883 | 2 à 4 pas | 0,732 unité |
| Seuil à l'ouverture | 5 743 | 1 à 5 pas | 0,680 unité |
| Budget final connu (témoin non causal) | 4 563 | 1 à 5 pas | 0,635 unité |

Le témoin non causal a un dépassement moyen plus bas, mais ferme moins de segments et laisse plus de masse ouverte : ne pas comparer cette seule moyenne comme un gain. Pour tester ces frontières sur marché, comparer aussi un témoin à durée appariée, ne jamais mettre le volume final du jour en dénominateur intrajournalier et conserver le segment ouvert. Aucune mesure de prévision, aucun marché lu. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
