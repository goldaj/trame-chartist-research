# J+1 · Tolérer un décalage entre motifs change les voisins, pas le verdict

On compare les 32 jours d'entraînement dont la courbe ressemble le plus à la veille, en imposant soit l’heure exacte, soit en tolérant un décalage d’au plus un bloc de trois heures. Le voisinage des 32 jours change sur **les 730 origines** de 2020–21. Cela ne se traduit pas par une meilleure précision du lendemain que TWIN.

| Bras | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Voisins sans décalage | 54,31 % | 50,88 % |
| Voisins avec décalage | 53,98 % | 52,31 % |
| Même décalage sur blocs réordonnés | 53,63 % | 52,25 % |

En 2021, l’élasticité fait 11 réparations et 24 dommages contre TWIN (IC95 % par mois −6,16 à −0,56 pp). Elle perd moins que le modèle à alignement fixe cette année, mais fait moins bien en 2020 et ne se distingue guère du témoin à blocs réordonnés. Le témoin obtient même un meilleur Brier en 2021 que l’ordre réel, encore sous TWIN. La similarité de forme et la pertinence pour la direction sont deux problèmes distincts. Aucune variante retenue ni recherche de nouvelle pénalité sur ces lots.

[Protocole](PROTOCOL.md) fixé au commit `856f7d7fc34043521515a2babaaf7aa28d6c271b`. 1 092 origines TRAIN avant 2020, décisions et cibles comparées à échéance identique; mutation t, lacune, déplacement d’un motif et garde UTC vérifiés. `python check.py <archive-Bitstamp> <prédictions-TWIN> ../20261215_h1_cross_venue_close_shape/check.py`; [scores](metrics.json), [code](check.py). Réserve fermée.