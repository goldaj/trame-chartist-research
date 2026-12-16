# J+1 — Le nombre de retours à l’ouverture ne se reproduit pas de façon stable sur 2018/19

Même correcteur que le [pilote 2020/21](../20261216_d1_open_revisit_clock/REPORT.md), sans changer la bande à ±0,1 %, la durée de mémoire ou le seuil de TWIN. Deux lots de 365 jours, amorces chronologiques séparées de 345 et 710 jours, garde de vingt jours. Les réponses entrent dans la mémoire seulement après clôture.

| BA directionnelle | 2018 | 2019 |
|---|---:|---:|
| TWIN | **49,917 %** | 52,500 % |
| Correcteur par côté et déplacement signé | 47,643 % | 49,824 % |
| + nombre de retours | 44,422 % | **54,861 %** |
| + tranche du dernier retour | 44,707 % | 53,863 % |
| + tranche tournée | 44,715 % | 54,678 % |

En 2019, le compte gagne **+5,037 points face au même correcteur sans compte** (IC mensuel [0,491 ; 9,636]), mais seulement +2,361 face à TWIN ([−4,833 ; +9,782]). En 2018, il est sous TWIN de 5,495 points ([−10,629 ; −0,954]). En reliant les précédents lots, TWIN est battu en **2019/2020**, pas en **2018/2021**. Le résultat suggère un effet limité à certains régimes, sans élément causal validé pour les identifier. Ne pas présenter ces quatre années exploratoires comme quatre confirmations indépendantes.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). UTC et mutation future vérifiés. `python check.py parent.py base.py`. Réserve fermée.
