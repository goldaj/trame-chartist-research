# J+1 · Égaliser les épisodes de mémoire évite une partie de la dégradation mais ne dépasse pas LAST

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), préenregistrement `f765e0be7fc58b3d2656e08c2ec13bfcb587fb7f`. 4 179 fixtures, 116 préfixes, deux replays CPU identiques. 72 scores dont 24 replays des bras ORIGIN. 

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | Borne vs LAST récente (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST-ORIGIN | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 | 0,000 |
| LAST-EPISODE | 55,941 | 53,068 | 46,597 | 55,632 | 51,005 | 57,362 | 0,000 |
| LAST-FIRST | 44,059 | 46,932 | 46,597 | 55,632 | 48,995 | 57,362 | 0,000 |
| COUNT-ORIGIN | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | -7,871 |
| COUNT-EPISODE | 56,174 | 54,716 | 46,458 | 55,321 | 51,022 | 57,362 | 0,000 |
| COUNT-FIRST | 56,305 | 54,716 | 51,621 | 48,470 | 48,798 | 50,862 | -10,908 |
| LAST-LEN-BAG-ORIGIN | 49,611 | 47,280 | 48,625 | 51,326 | 51,869 | 47,182 | -14,571 |
| LAST-LEN-BAG-EPISODE | 55,941 | 53,068 | 46,597 | 55,632 | 51,005 | 57,362 | 0,000 |
| LAST-LEN-BAG-FIRST | 48,382 | 46,886 | 46,411 | 49,919 | 50,954 | 50,185 | -11,420 |
| LAST-FULL-ORIGIN | 50,209 | 48,810 | 49,102 | 51,041 | 50,325 | 46,388 | -15,044 |
| LAST-FULL-EPISODE | 53,964 | 51,319 | 45,675 | 56,491 | 51,787 | 57,316 | -0,636 |
| LAST-FULL-FIRST | 48,332 | 46,905 | 47,026 | 49,892 | 48,014 | 49,563 | -11,184 |

| Fenêtre | Origines TRAIN | Épisodes TRAIN | Groupes répétés | Max usages |
|---|---:|---:|---:|---:|
| 2015 | 695 | 327 | 164 | 10 |
| 2016 | 1060 | 509 | 255 | 10 |
| 2017 | 1425 | 713 | 352 | 10 |
| 2018 | 1791 | 903 | 443 | 10 |
| 2019 | 2156 | 1067 | 534 | 10 |
| 2020–21 | 2521 | 1270 | 633 | 10 |

Sur 2020–21, LAST-FULL-EPISODE 57,316 contre même contenu ORIGIN 46,388 % (+10,927 pp, borne +6,730), mais LAST 57,362 (différence -0,046 pp, borne -0,636). 8 réparations toutes de hausses et 7 dégradations toutes de non-hausses : une correction nette, mais baisse de BA. Les bras COUNT-EPISODE/LEN-BAG-EPISODE reproduisent exactement LAST, zéro bascule. Masses TRAIN = 2 521 origines ou 1 270 épisodes dont 633 répétés ; masse de classes non-hausse/hausse 1158/1363 avant, 593,826/676,174 après. Le poids égal d'épisode modifie à la fois la distribution et l'échelle du lissage de masse 4 ; aucun effet purement attribuable à l'épisode sans témoin de masse totale (à préenregistrer séparément). En 2015/16/17/19 LAST-EPISODE inverse toutes les décisions du LAST-ORIGIN, gain ou perte selon l'année ; la longueur du TRAIN et le changement de poids peuvent retourner l'orientation. En 2018 FULL-EPISODE 56,491 % contre 55,632 %, borne −0,014 pp, pas de confirmation ; en 2019 51,787 % contre 48,995 % borne −5,623 pp. Aucune promotion ni retune. La correction de pseudorépétition est une piste de méthode, pas un accroissement d'information. Réserve fermée.
