# Transfert horaire de la recomposition du token monde

[Protocole](PROTOCOL.md) gelé au commit e0836c213adbfe46be0a5c1f1841d5c3c1e24c01. Trois tables, 24 rejeux, 12 SHA, 1428 TRAIN et 1418 TEST par cible. EXACT=COUNT à1,11e−16 près et mêmes décisions. BA en %.

| Cible | LAST | COUNT | EXACT | K-EXCH | ATTR-GLOBAL | ATTR-OWN | COARSE-ATTR | LAG-ATTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56.846 | 55.594 | 55.594 | 55.594 | 55.594 | 55.594 | 55.369 | 50.516 |
| LTC | 53.737 | 53.737 | 53.737 | 54.055 | 54.055 | 54.055 | 54.055 | 53.259 |
| ETH | 54.882 | 54.528 | 54.528 | 53.057 | 53.057 | 54.528 | 54.652 | 51.666 |

BTC COUNT/EXACT/K-EXCH/ATTR-GLOBAL/ATTR-OWN mêmes décisions **55,594 %**, sous LAST56,846. ATTR-OWN NLL .687191 vs COUNT .687786 mais encore perd LAST .684443 ; pas de gain direction. LTC attribution54,055 vs LAST53,737, borne −1,470 pp, ETH 53,057–54,652 sous LAST54,882. Aucun gain transporté aux trois cibles. [Agrégats](metrics.json), [code](run.py), pas CUT apparié, réserve fermée, aucune promotion.
