# Vote multi-actifs des queues signées d'amplitude — J+1

**Verdict : pas de gain transportable.** 64 évaluations, 4096 fixtures, 16 SHA natifs vérifiés. [Protocole](PROTOCOL.md) gelé dans `e3a8423c9677b07cffaedfaabd465727eab52884`, [code](run.py), [agrégats](metrics.json). BTC/ETH/XRP/LTC USD, trois pairs sans cible dans le vote. TRAIN 347 puis712 jours, DEV365/731.

| Cible | DEV | LAST | COUNT | TAIL | REST | BAG | ROT | REVERSE | LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 47.615 | 52.219 | 49.877 | 52.733 | 53.250 | 48.380 |
| ETH | 2019 | 56.510 | 53.396 | 54.315 | 56.972 | 51.650 | 52.062 | 50.945 | 49.456 |
| XRP | 2019 | 58.100 | 56.689 | 53.560 | 56.900 | 55.264 | 55.505 | 57.919 | 55.053 |
| LTC | 2019 | 53.709 | 53.724 | 49.002 | 52.140 | 53.611 | 54.730 | 51.374 | 54.737 |
| BTC | 2020–21 | 57.362 | 59.011 | 52.649 | 47.761 | 52.870 | 53.330 | 53.351 | 49.107 |
| ETH | 2020–21 | 55.271 | 55.506 | 53.681 | 54.456 | 54.399 | 53.363 | 54.828 | 52.769 |
| XRP | 2020–21 | 56.684 | 57.029 | 53.983 | 52.676 | 54.987 | 52.099 | 54.202 | 54.563 |
| LTC | 2020–21 | 53.245 | 51.533 | 51.639 | 50.075 | 49.130 | 52.119 | 53.252 | 50.069 |

BA en %, support apparié par cible. BTC récent TAIL52,649 vs COUNT59,011, −44 correctes nettes, borne −10,102 pp; REST47,761 (−71 nettes); BAG52,870 ; aucun témoin n'améliore COUNT. Le vote TAIL est distinct de BAG/ROT/REVERSE/LAG sur 601/628/624/367 origines. Pour ETH 2019 REST56,972 vs COUNT53,396, +13 correctes nettes, borne −0,003 pp; il ne dépasse pas robustement LAST56,510 et revient à54,456 vs55,506 en 2020/21. LTC TAIL51,639 vs COUNT51,533, deux correctes nettes, borne négative et LAST53,245 supérieur. Aucun résultat stable sur quatre cibles. Les périodes réutilisées ne sont pas indépendantes et les actifs sont liés; bootstrap descriptif. TWIN non apparié, aucun 60% confirmé, pas de promotion, réserve fermée.
