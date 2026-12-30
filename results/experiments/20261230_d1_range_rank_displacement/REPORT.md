# Déplacement ordinal rendement-étendue J+1 — résultat négatif

[Protocole et code gelés avant calcul](https://github.com/goldaj/trame-chartist-research/commit/013e5b73448780e3ba0b4237bf58ecad303d4f5c). Source bornée Bitstamp identique au [parent Kendall](../20261230_d1_return_range_kendall/REPORT.md), aucune donnée de la réserve. Exécutions synchrones Node/V8 12,236 et 11,933 s, sorties identiques (FNV64 JSON 0b4f8d1dcc992239), 72/72 BA parent reproduites, 6 561 fixtures et 116 préfixes. 6 558/6 558 différences L1/L2 réel vs rotation sur fixtures ; distinction structurelle seulement. Rejouer `node run.js <csv_borné>`. 108 scores/rejeux, 36 nouveaux.

| Test | N | LAST | COUNT8 | RANGE-L1 | L1-ROT | RANGE-L2 | L2-ROT | ABS-L1 | ABS-L1-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 50,225 | 44,508 | 50,524 | 44,953 | 46,056 | 44,561 |
| 2016 | 366 | 46,932 | 54,954 | 49,579 | 46,438 | 47,280 | 47,473 | 50,385 | 46,502 |
| 2017 | 365 | 53,403 | 49,180 | 49,809 | 52,016 | 47,308 | 48,462 | 47,763 | 48,499 |
| 2018 | 365 | 55,632 | 51,347 | 52,463 | 53,218 | 54,118 | 51,795 | 51,557 | 52,771 |
| 2019 | 365 | 48,995 | 50,239 | 49,044 | 47,630 | 47,947 | 49,527 | 49,441 | 50,150 |
| 2020–2021 | 731 | 57,362 | 52,992 | 49,530 | 51,730 | 54,340 | 48,345 | 53,091 | 53,621 |

**RANGE-L2** atteint le maximum de BA sur 2020–21 : 54,340 % vs LAST 57,362 %, 136 réparations et 138 dégâts mais répartition très dissymétrique (classe 0 11R/124D ; classe 1 125R/14D), 498 codes différents du parent signé, 690/731 double appui. Borne inférieure absolue 51,656 %, delta LAST −6,599 pp et COUNT −1,683 pp. Rotation 48,345 %, écart descriptif ; pas une preuve de gain contre référence. L1 49,530 % contre rotation 51,730 %, ABS-L1 53,091 % contre rotation 53,621 %. Le signe absolu ne répare pas le résultat. Contrairement au L2 prix-volume GRAM, L2 étendue modifie de nombreuses décisions, mais la dissymétrie annule l'espoir de correction. 

Le maximum de plafond double appui, toutes fenêtres et tous nouveaux bras, **57,362 %** (six plafonds récents exactement LAST à la tolérance numérique). 2/36 bornes positives LAST, 0 COUNT, zéro les deux, zéro BA/plafond ≥60 %. Aucun alias exact de décision LAST ; codes et décisions changent, mais le partitionnement reste incapable d'atteindre l'objectif même rétrospectivement dans ces fenêtres. Aucun réglage complémentaire, aucune promotion, aucune conclusion de rentabilité. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json).
