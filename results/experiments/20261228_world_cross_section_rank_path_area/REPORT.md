# Aire des chemins de rangs transversaux prix/activité

[Protocole avant fit](PROTOCOL.md). 16 empreintes sources, 59 049 fixtures brutes sans reclassement interne, 45 240 aires non nulles, 9 couples association/signe et 1 944 vérifications de permutation/égalités (81×24). Deux sorties identiques SHA-256 `060f7f9f1d783376d8bd7fe8e66d163f0310cc27fbac20c4010077bde9805bb0`. 64 évaluations/replays, BTC/ETH/XRP/LTC, dates et supports identiques, 352/717 entrées TRAIN selon fenêtre. Aucune réserve ni prix par cas publié.

| Actif / fenêtre | LAST | COUNT | RANK | ACTIVITY | ASSOC | AREA | AREA-LAG | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,968 | 50,090 | 51,950 | 54,048 | 51,970 | 50,293 | 51,755 |
| BTC 2020–21 | 57,362 | 59,011 | 56,774 | 57,350 | 50,921 | 53,593 | 55,272 | 50,713 |
| ETH 2019 | 56,510 | 53,396 | 52,307 | 47,879 | 54,228 | 54,482 | 54,933 | 49,504 |
| ETH 2020–21 | 55,271 | 55,506 | 52,907 | 53,944 | 54,540 | 55,381 | 55,616 | 50,174 |
| XRP 2019 | 58,100 | 56,689 | 54,344 | 56,727 | 60,498 | 51,727 | 55,460 | 51,591 |
| XRP 2020–21 | 56,684 | 57,538 | 55,608 | 55,938 | 53,245 | 56,813 | 55,481 | 53,092 |
| LTC 2019 | 53,709 | 53,724 | 50,938 | 50,195 | 53,108 | 52,590 | 51,734 | 49,820 |
| LTC 2020–21 | 53,245 | 51,533 | 52,530 | 53,639 | 51,586 | 49,752 | 51,509 | 51,593 |

XRP 2019 COUNT-ASSOC atteint 60,498 % vs COUNT 56,689 % (+3,808 pp, borne +1,470 pp, 26 réparations/11 dégradations) et vs LAST 58,100 %, +2,398 pp, borne −0,917. Le résultat ne mesure pas BTC, ni l'aire elle-même. En 2020/21, le même bras tombe à 53,245 % vs COUNT57,538 %, borne −6,261. Pas de transport. BTC COUNT59,011 reproduit le repère monde, COUNT-AREA53,593 et AREA-LAG55,272 ; la classe fine JOIN 50,713 %. LTC COUNT-ACTIVITY53,639 vs COUNT51,533, borne −0,417, preuve insuffisante. Le chemin orienté ne domine pas les témoins statiques.

Aucun modèle promu. Même époque commune aux actifs, ni preuve indépendante ni objectif BTC 60 % confirmé ; TWIN non apparié. Les rangs de volume sont relatifs à la propre histoire de chaque actif, non interchangeables avec des volumes absolus. Ne pas retoucher les seuils sur ces dates. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_D1 LTC_D1`. [Métriques](metrics.json).
