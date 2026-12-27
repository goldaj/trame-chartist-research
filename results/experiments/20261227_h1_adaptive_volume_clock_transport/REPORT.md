# Transfert horaire de l'horloge de volume adaptative

Protocole avant fit 6469c7e22ea1f78d567ae7a008dbb90135066275, 70 fixtures et choc volume,16 SHA, deux replays identiques. Trois segments reset aux trous,8733 TRAIN et deux fenêtres DEV 1437+1437 heures. 7 fits,14 évaluations.

| Fenêtre | N | Émissions volume/lag/fixe | Tokens différents du fixe | Tokens différents du lag | LAST | VOLUME |
|---|---:|---|---:|---:|---:|---:|
| 2019AugSep | 1437 | 325/325/359 | 1083 | 993 | 55,056 % | 55,592 % |
| 2019NovDec | 1437 | 332/332/359 | 1147 | 985 | 56,864 % | 56,345 % |

Les cinq bras OPEN-AGE/FIX4/LAG-VOLUME/CLOSED-SIGN/CLOSED-LENGTH reproduisent rigoureusement LAST malgré abondantes divergences de tokens. VOLUME août/septembre 55,592 % vs 55,056 %, 44 changements, borne −0,258 pp ; novembre/décembre 56,345 % vs56,864 %,42 changements, borne−1,171 pp. Pas de transport ; le changement de frontière et de contenu ne constitue pas un signal prouvé. Volume agrégé, non flux d'ordres, pas de réoptimisation sur ce lot. CUT gelé non apparié, réserve fermée, pas de confirmation indépendante. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
