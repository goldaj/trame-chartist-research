# H+1 — La cause de la frontière enrichit le token, pas la direction

Quand on inverse le volume tout en conservant la même durée de segment, le type (prix, volume, simultané ou ouvert) change sur **771/15 139** et **1 090/15 576** origines, soit **5,09 % et 7,00 %**. La séparation observée sur la fixture se retrouve donc sur ces deux lots Bitstamp, sans que cela suffise pour prévoir le sens.

| Direction équilibrée, 17 520 h par lot | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT local | 57,27 % | 55,31 % |
| Type chronologique | 57,31 % | 55,21 % |
| Type aux volumes inversés | 57,23 % | 55,31 % |
| Âge seul | 57,26 % | 54,99 % |
| Recalibration sans token | 57,36 % | 55,10 % |

Type chronologique vs CUT : +0,039 point [−0,269 ; +0,380] puis −0,096 [−0,396 ; +0,193]. Il ne bat pas le témoin inversé sur les deux lots. La proportion de segments ouverts tombe de 43,7 % à 13,1 % entre lots ; les seuils sont appris séparément sur leurs TRAIN, donc ne pas attribuer cet écart uniquement au marché. Le Brier est très proche de celui du témoin aux volumes inversés. Contrôle H1 du dépôt, audit de la fenêtre dans le chemin d’exécution, rejeu par troncature réussi. Aucun cas de réserve. Rejouer avec le [garde-fou](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py) blob f3eb26412ca8175b3bab8487df6b69909012dea7 sous le nom `guard.py` à côté de `check.py`, un fil, et la base épinglée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
