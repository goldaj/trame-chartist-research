# Aire orientée de chemin rang-prix / rang-volume – J+1

[Protocole avant fit](PROTOCOL.md). 59 049 couples synthétiques, 47 510 aires non nulles ; les neuf couples association/signe d'aire sont atteints et les invariances triangulation, rotation, inversion temporelle, échange des axes, transformations monotones sont vérifiées. Aire doublée maximale 25 sur les fixtures ternaires (pas un maximum général). Deux exécutions identiques. Données Bitstamp D1 strictement 2012–2021, empreinte FNV1a64 vérifiée, 42 évaluations sur six fenêtres historiques. Cible, support, seuil et pseudo-masse identiques entre bras, aucun recalage.

| Fenêtre | LAST | COUNT-LAST | ASSOC | AREA | ABS-AREA | ASSOC-AREA | AREA-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 51,255 | 50,305 | 44,224 | 44,224 | 49,560 | 44,475 |
| 2016 | 53,068 | 53,205 | 46,026 | 53,929 | 54,432 | 55,559 | 50,110 |
| 2017 | 46,597 | 47,599 | 46,706 | 53,279 | 48,518 | 48,211 | 45,093 |
| 2018 | 55,632 | 48,428 | 52,032 | 52,000 | 45,390 | 50,751 | 46,798 |
| 2019 | 51,005 | 52,798 | 47,151 | 55,741 | 48,042 | 45,438 | 55,414 |
| 2020–21 | 57,362 | 50,338 | 52,462 | 50,918 | 53,041 | 49,760 | 49,070 |

## Décision

2017 : AREA 53,279 % contre LAST 46,597 %, +6,682 points, 88 réparations / 59 dégradations ; bornes des deltas par blocs +2,409 pp vs LAST, +0,768 vs COUNT-LAST, +2,814 vs ASSOC et +2,306 vs AREA-LAG. L'aire orientée porte bien une information distincte de l'association statique sur ce lot. En 2019, AREA 55,741 % vs LAST 51,005 %, mais l'incertitude et AREA-LAG (55,414 %) empêchent d'établir un effet temporel spécifique.

En 2020/21, AREA 50,918 % vs LAST 57,362 %, 137 réparations /184 dégradations, borne −10,304 pp. ABS-AREA 53,041 %, ASSOC 52,462 %, ASSOC-AREA 49,760 %. La combinaison n'améliore pas le transport. Pas de nouvelle validation indépendante ni 60 % confirmé. Le score TWIN gelé 56,317 % n'est pas apparié. Piste de représentation à retenir pour transfert à H1 uniquement sans ajustement ; pas de promotion.

Rejouer `node run.js CSV_BORNE_2012_2021.csv` (en-tête + 3653 lignes, exact LF). Seuls agrégats, aucune prévision individuelle ni cours publiés. [Métriques](metrics.json).
