# Déplacement ordinal prix-volume J+1 — résultat négatif

[Protocole et code gelés avant calcul](https://github.com/goldaj/trame-chartist-research/commit/af4ea8f6eef907be18cd3e95e0de12b4a2feb5c0). Source bornée Bitstamp identique au [parent Kendall](../20261230_gram_d1_volume_kendall/REPORT.md), aucune donnée de la réserve. Exécutions synchrones Node/V8 10,572 et 10,357 s, sorties identiques (FNV64 JSON 99da4cf6bcf1d8b6), 72/72 BA parent reproduites, 6 561 fixtures et 116 préfixes. 6 558/6 558/6 166 différences L1/L2/moment réel vs rotation sur fixtures ; distinction structurelle seulement. Rejouer `node run.js <csv_borné>`. 108 scores/rejeux, 36 nouveaux.

| Test | N | LAST | COUNT8 | L1 | L1-ROT | L2 | L2-ROT | MOMENT | MOMENT-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 48,111 | 46,881 | 48,959 | 44,059 | 43,428 | 48,832 |
| 2016 | 366 | 46,932 | 54,954 | 47,555 | 47,482 | 45,824 | 48,434 | 47,381 | 48,049 |
| 2017 | 365 | 53,403 | 49,180 | 53,246 | 50,360 | 48,059 | 54,554 | 50,576 | 51,250 |
| 2018 | 365 | 55,632 | 51,347 | 52,555 | 52,949 | 53,714 | 53,550 | 53,666 | 55,421 |
| 2019 | 365 | 48,995 | 50,239 | 49,689 | 48,708 | 50,334 | 46,385 | 52,069 | 44,606 |
| 2020–2021 | 731 | 57,362 | 52,992 | 46,864 | 50,091 | 56,415 | 49,039 | 53,464 | 50,609 |

**L2** atteint le maximum de BA sur 2020–21 : 56,415 % vs LAST 57,362 %, 9 réparations, 14 dégâts ; classe 0 1R/14D et classe 1 8R/0D. 513 codes distincts du parent signé, double appui 701/731. Borne inférieure absolue 53,333 %, delta LAST −2,012 pp, COUNT +0,172 pp. Rotation 49,039 %, écart descriptif, pas de test direct apparié L2 vs rotation. Plafond double appui exactement LAST : 57,362 %. L1 46,864 % contre rotation 50,091 %, MOMENT 53,464 % contre rotation 50,609 %. L1 et moment font nettement plus de bascules que L2 mais détériorent la référence. 

Plafond soutenu maximal MOMENT-ROT 2018 59,110 %, réel 55,421 %, 87R87D, borne LAST −5,454 pp. Cap récent max57,981 MOMENT, réel53,464. Sur les 36 nouveaux scores : 3 bornes positives LAST, 2 COUNT, zéro les deux, zéro BA/plafond double appui ≥60 %. Un alias exact LAST. Le signal de distance ne sélectionne pas suffisamment les corrections, même quand les rangs diffèrent et que l'appui est élevé. Aucun réglage complémentaire, aucune promotion, aucune conclusion de rentabilité. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json).
