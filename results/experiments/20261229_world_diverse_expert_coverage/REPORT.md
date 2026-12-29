# Multi-actifs J+1 — Neuf experts, diversité des décisions

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux replays strictement identiques, 16 SHA, 188 contrôles de préfixe et alphabet, 160 TRAIN base / 184 routeur ; 8 fenêtres et 13 bras = 104 évaluations. Pas de donnée ajoutée ni de réserve.

| Actif / fenêtre | LAST | COUNT8 | PEERCOUNT | Vote | Signature | Oracle 8 propres | Oracle + peer | Origines signature inédite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 47,367 | 51,005 | 51,005 | 46,502 | 91,857 | 91,857 | 18/365 |
| BTC 2020–21 | 57,362 | 55,636 | 57,362 | 57,362 | 52,009 | 94,368 | 94,368 | 55/731 |
| ETH 2019 | 56,510 | 51,904 | 52,652 | 54,786 | 54,612 | 96,992 | 97,786 | 81/365 |
| ETH 2020–21 | 55,271 | 51,169 | 57,356 | 56,238 | 55,185 | 97,430 | 97,886 | 194/731 |
| XRP 2019 | 58,100 | 53,899 | 56,267 | 58,356 | 55,445 | 97,979 | 97,979 | 39/365 |
| XRP 2020–21 | 56,684 | 51,982 | 55,998 | 56,005 | 54,374 | 93,675 | 94,224 | 74/731 |
| LTC 2019 | 53,709 | 54,032 | 53,311 | 54,249 | 51,404 | 98,356 | 98,626 | 42/365 |
| LTC 2020–21 | 53,245 | 55,104 | 54,096 | 54,130 | 49,518 | 96,562 | 96,851 | 98/731 |

**Lecture oracle, non prédictive :** les 8 experts propres atteignent 91,857–98,356 % de couverture en connaissant la réponse. Le neuvième augmente la couverture d'au plus 0,794 pp (ETH 2019). Pour BTC, aucun gain oracle ; PEERCOUNT et VOTE reproduisent LAST sur les deux fenêtres. La meilleure paire BTC inclut WEEKDAY proche du hasard, donc l'addition de directions contradictoires ne mesure pas à elle seule une information prédictive.

**BTC 2020/21 :** GAPBODY 57,488 % vs LAST57,362 (1R0H, borne 0 ; contre COUNT8 79R75H borne −1,121). SIGNATURE 52,009 % vs LAST, 76R111H, borne −8,150. Ne pas promouvoir. ETH : peer seul 57,356 % récent, borne −0,102 pp vs LAST ; les agrégations ne le battent pas. LTC CLOSELOCATION 56,697 % en 2019 vs LAST53,709 (52R40H, borne +0,649), vs COUNT8 borne +0,143 et vs PEERCOUNT +0,790, puis 52,013 % en 2020/21 (74R91H contre LAST, borne −3,511). Local, non transporté. Aucun résultat robustement supérieur aux trois témoins sur les deux fenêtres d'un actif.

**Décision :** il existe une diversité descriptive importante mais l'ajout d'un contexte de marché déjà agrégé change peu l'oracle des signaux disponibles. Le petit ensemble d'apprentissage du routeur (184 jours sur 512 signatures possibles) rend la combinaison exacte fragile. Aucun gain transporté, aucune promotion, réserve fermée.
