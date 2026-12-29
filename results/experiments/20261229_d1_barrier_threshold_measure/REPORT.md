# La longueur des intervalles affine la masse des tokens, sans avantage robuste

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 120 scores (72/72 BA du parent reproduites exactement, 48 nouveaux), 6 564 fixtures, 116 préfixes, deux replays identiques (22,913 et22,348 s). Mesure uniforme de la largeur ±10 % : les longueurs ouvertes sont des entiers dans l'échelle ×20, et chaque origine distribue exactement une unité de masse. Le code à un seuil isolé peut appartenir à l'ensemble de largeur sans avoir de masse (fixture réussie). Le certificat sur tous seuils est différent de la majorité de largeur, même quand les choix coïncident.

| Fenêtre | LAST | REAL poids égal SHARED-ALL | REAL LENGTH-NOM | REAL LENGTH-VOTE | REAL LENGTH-ALL | ROT LENGTH-VOTE |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 50,305 | 52,482 | 52,482 | 51,934 | 50,572 |
| 2016 | 46,932 | 51,914 | 52,537 | 52,857 | 51,346 | 50,934 |
| 2017 | 53,403 | 52,298 | 52,190 | 52,190 | 53,557 | 51,700 |
| 2018 | 55,632 | 51,284 | 49,329 | 49,329 | 50,746 | 58,973 |
| 2019 | 48,995 | 50,789 | 48,529 | 48,529 | 50,141 | 50,807 |
| 2020–21 | 57,362 | 51,089 | 50,311 | 50,461 | 50,964 | 48,616 |

**Support :** aucun code de masse nulle sur les 2 557 origines TEST dans chaque lecture (REAL/ROT), contrairement à la fixture. Donc la règle d'unanimité sur support positif n'écarte pas de code isolé sur ce lot. Le nouvel ajustement des masses change néanmoins 32/731 choix nominaux vs table uniforme récente en REAL, 12/731 en ROT. Cela isole un effet de pondération d'entraînement, pas une preuve d'incertitude du prix.

2020/21 : REAL-LENGTH-VOTE 50,461 % (147R191D) contre RAW49,254 (borne +0,295 pp) mais LAST57,362 (borne −11,142 pp), SHARED-ALL51,089 (−2,190 pp), ROT-LENGTH-VOTE (-1,013 pp). RAW-LENGTH-VOTE49,404 et LENGTH-ALL50,964 vs LAST toujours nettement inférieurs. 2015 : longueur 52,482 vs LAST44,059, borne +3,271 mais COUNT55,274 supérieur et contrôle rotation proche ; pas de transport. 2018 rotation 58,973 % vs REAL49,329, borne vs LAST −2,259 pp : ne pas traiter le score du témoin comme découverte. La masse de largeur est une hypothèse géométrique, non une loi de perturbation instrumentale ; aucun intérêt à retuner la largeur sur ce lot. Aucun nouveau candidat promu, TWIN gelé descriptif, réserve fermée.

Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>` ; FNV vérifiée.
