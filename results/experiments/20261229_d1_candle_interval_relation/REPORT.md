# Relations topologiques entre deux bougies J+1 — résultat exploratoire

29 décembre 2026, 01 h 30. [Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Commit préalable `0a172a4105b72fa6e28febb096dd3507fef9900e`. 441/441 couples d'intervalles synthétiques (y compris ponctuels), réflexion/inversion et invariance affine contrôlées ; préfixes contrôlés tous les 97 pas. Deux replays identiques (10,319 s et 10,730 s). 48 évaluations sur six fenêtres historiques, aucun nouvel achat ou accès à la réserve.

| Fenêtre | TRAIN | TEST | LAST | COUNT8 | RANGE | BODY | UNORIENTED | DISAGREE | LAG | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1057 | 365 | 44,059 % | 56,571 % | 44,176 % | 45,055 % | 47,497 % | 48,823 % | 50,953 % | 46,735 % |
| 2016 | 1422 | 366 | 46,932 % | 55,256 % | 48,498 % | 47,601 % | 47,527 % | 47,289 % | 48,388 % | 45,119 % |
| 2017 | 1788 | 365 | 46,597 % | 49,180 % | 45,782 % | 50,100 % | 45,336 % | 47,615 % | 48,751 % | 46,553 % |
| 2018 | 2153 | 365 | 44,368 % | 50,620 % | 47,208 % | 44,553 % | 43,536 % | 44,918 % | 49,176 % | 45,748 % |
| 2019 | 2518 | 365 | 51,005 % | 50,506 % | 50,437 % | 47,214 % | 51,005 % | 52,696 % | 46,582 % | 54,664 % |
| 2020–21 | 2883 | 731 | 57,362 % | 53,069 % | 49,428 % | 49,998 % | 57,362 % | 54,075 % | 47,333 % | 54,929 % |

Sur 2020–21 :

| Bras | Borne inférieure 95 % appariée vs LAST (pp) | Réparées / dégradées | Cellules TRAIN / inédites TEST |
|---|---:|---:|---:|
| LAST | 0,000 | 0 / 0 | 2 / 0 |
| COUNT8 | -7,653 | 97 / 130 | 16 / 0 |
| RANGE | -11,579 | 169 / 206 | 9 / 0 |
| BODY | -11,499 | 155 / 206 | 12 / 0 |
| UNORIENTED | 0,000 | 0 / 0 | 5 / 0 |
| DISAGREE | -6,217 | 76 / 117 | 4 / 0 |
| LAG | -14,751 | 187 / 268 | 10 / 0 |
| JOINT | -5,768 | 123 / 133 | 47 / 0 |

**Conclusion.** RANGE et BODY codent réellement des informations distinctes (420/731 désaccords de relation en 2020–21) et RANGE diffère du retard sur 505/731, mais l'orientation de plage n'est pas utile au score : RANGE 49,428 %, BODY 49,998 %, JOINT 54,929 % contre LAST 57,362 %. UNORIENTED reproduit exactement LAST dans la fenêtre récente et en 2019. Le produit couvre 47 cellules sur 98 nominales, zéro cellule TEST inédite en 2020–21 ; ce résultat n'établit pas à lui seul quelles autres cellules sont structurellement impossibles. DISAGREE et LAG font mieux que LAST en 2015 (bornes +1,385 et +2,201 pp), mais perdent largement face à COUNT8 (bornes −12,386 et −10,522 pp). JOINT en 2019 atteint 54,664 % mais borne −1,527 pp vs LAST, −0,512 pp vs COUNT. Aucun gain robuste face aux deux témoins, aucun transport. Ne pas retuner ces relations sur les mêmes dates. La géométrie distincte ne garantit pas de nouvelles directions utiles.

Source et cohorte identiques au protocole ; 48 évaluations, deux reproductions et aucun résultat par origine publié. La réserve 2022–26 est fermée ; CUT/TWIN ne sont pas reproduits ici. Les tests sont historiques exploratoires, pas une preuve de performance en production.
