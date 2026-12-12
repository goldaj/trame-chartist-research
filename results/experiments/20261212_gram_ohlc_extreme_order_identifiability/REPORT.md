# GRAM — L'ouverture ou la clôture peut lever une partie de l'ambiguïté OHLC

[Protocole](PROTOCOL.md) c8bbdf0. `python check.py`, 100 configurations non plates sur cinq niveaux. Les résultats décrivent la grille synthétique, pas une fréquence BTC.

| Ordre garanti | Cas |
|---|---:|
| Premier et dernier extrême | 40 |
| Premier seulement | 20 |
| Dernier seulement | 20 |
| Aucun | 20 |

Exemple : O=2, L=0, H=4, C=4. Les trajets 2→0→4 et 2→4→0→4 sont compatibles, donc le dernier extrême est haut, mais pas nécessairement le premier. Une ouverture à 0 fixe en revanche le premier extrême bas. Si ouverture et clôture sont intérieures, les quatre paires premier/dernier sont possibles ; les retours au même bord sont permis. Garder les égalités sur marché natif, pas des égalités créées par arrondi. Un flux OFLC dérivé d'un mid ou d'une place peu active exige une vérification de sémantique avant interprétation.

Le témoin sans ordre de [TALON](../20261206_s3r_exotic_talon/REPORT.md) ne prétendait pas connaître l'ordre intraminute. Ce nouveau codage ne récupère que ce qui est forcé ; à valider ultérieurement contre information d'open/close et masque seuls. Pas de score, réserve fermée.
