# État causal minimal du parseur prix/volume signé

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/23f6df6adbb35e9b28bb076d8be9446955b5a686/research/glass_ceiling/20261228_signed_volume_parser_minimal_state/PROTOCOL.md). Transducteur sur alphabet synthétique fini, pas de prix de marché. 887 états ouverts accessibles, 7 096 transitions, tous contrôlés au quotient. Raffinement 1 → 96 → 248 → 366 → 393 → 393 classes, soit **393 états minimaux**. Le quotient grossier (longueur, deux signes) ne donne que 45 états et ne conserve pas les sorties futures.

| Longueur | États ouverts | Classes minimales | Classes par signes | Émissions possibles |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 |
| 1 | 8 | 8 | 2 | 0 |
| 2 | 25 | 25 | 7 | 2 |
| 3 | 61 | 61 | 7 | 0 |
| 4 | 101 | 101 | 7 | 2 |
| 5 | 157 | 103 | 7 | 2 |
| 6 | 229 | 63 | 7 | 2 |
| 7 | 305 | 31 | 7 | 2 |
| 8 | 0 | 0 | 0 | 9 |

**Témoin exact :** après la lettre synthétique (-2,1) ou (-2,2), les états sont (-2,-1,1) et (-2,-2,1) : mêmes deux signes et même longueur. La lettre (+1,2) fait fermer le premier à (-1,+1,2), mais le second reste ouvert (somme volume signée nulle). Ce séparateur d'une lettre est minimal puisqu'aucune sortie supplémentaire n'existe sans lettre. Le champ signe/âge émis n'est donc pas un état suffisant pour poursuivre le parseur.

La règle garantit pour toute suite, y compris valeurs réelles, que les seules fermetures de longueur 2–7 ont deux signes opposés non nuls ; à longueur 8 le cap n'impose pas de contrainte supplémentaire de signe. Sur **ce seul alphabet discret**, les deux émissions opposées apparaissent aux longueurs 2,4,5,6,7 et les neuf paires à 8. Longueur 3 impossible : avec deux signes de même sens et un opposé, les deux poids du sens majoritaire totalisent au moins2 tandis que celui du minoritaire vaut au plus2, pour les retours comme pour le volume. Les deux sommes ne peuvent avoir des signes strictement opposés. Ce raisonnement ne s'étend pas aux amplitudes réelles quelconques.

Le raffinement depuis une seule classe sépare par sorties sur mots de longueur croissante ; au point fixe les signatures de toutes les transitions concordent avec leurs classes de destination. Toute partition stable préservant les émissions doit raffiner chacune des étapes, donc les 393 classes forment le plus petit transducteur sur cet alphabet et ces sorties. Une compression de l'état de mise à jour n'est pas une réduction garantie de l'alphabet émis ni une amélioration de direction. Aucun backtest supplémentaire, aucune réserve. 

[Code](run.js) · [Métriques synthétiques](metrics.json), `node run.js`.
