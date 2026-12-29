# Rang temporel des fins d'excursion des pairs · J+1

Préenregistrement 1aa9809b9f383f2baa9e8c4f7d005165014d4331. [Protocole](PROTOCOL.md), même source Bitstamp 2018–21 16 SHA, 148 TRAIN, quatre actifs/deux fenêtres. 104 scores dont 48/48 BA parent exactes, 25 815 fixtures et 188 préfixes, deux replays identiques 6,848 s et 7,076 s. 

| Actif / période | LAST | PEER-SIGN | COUNT | RANGE-POS | BODY-POS | CENTRAL | TIME | OLD | ROT | LAG | DISP | MAX | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 52,368 | 51,651 | 52,717 | 53,032 | 53,148 | 49,358 | 51,004 | 50,488 | 51,917 | 52,766 | 50,439 | 50,439 |
| BTC 2020–21 | 57,362 | 56,740 | 57,365 | 58,793 | 59,335 | 57,267 | 58,205 | 57,442 | 58,551 | 57,114 | 55,674 | 57,715 | 57,715 |
| ETH 2019 | 56,510 | 52,593 | 52,652 | 54,747 | 56,363 | 53,767 | 54,413 | 55,422 | 52,219 | 56,441 | 54,051 | 56,158 | 54,992 |
| ETH 2020–21 | 55,271 | 57,646 | 57,356 | 56,031 | 57,164 | 55,644 | 57,386 | 57,317 | 56,460 | 54,235 | 54,498 | 55,878 | 55,727 |
| XRP 2019 | 58,100 | 56,267 | 56,267 | 55,897 | 56,199 | 55,701 | 55,226 | 55,106 | 56,222 | 57,428 | 55,294 | 58,590 | 54,729 |
| XRP 2020–21 | 56,684 | 55,998 | 55,998 | 54,861 | 54,731 | 54,620 | 55,832 | 54,774 | 54,710 | 55,407 | 52,613 | 56,522 | 54,953 |
| LTC 2019 | 53,709 | 54,332 | 54,557 | 54,782 | 53,649 | 56,411 | 53,971 | 53,971 | 53,116 | 53,979 | 50,601 | 54,932 | 54,414 |
| LTC 2020–21 | 53,245 | 51,973 | 51,372 | 53,970 | 52,936 | 53,149 | 52,622 | 52,622 | 53,995 | 51,037 | 49,566 | 52,214 | 51,573 |

### Le moment terminal ne transporte pas un gain
- BTC récent TIME 58,205 % vs LAST 57,362, borne −0,995 pp, vs COUNT 57,365 borne −0,910. ROT 58,551 dépasse TIME en BA, et BODY 59,335 reste au-dessus. TIME diffère de OLD/ROT/LAG dans 147/145/164 codes sur 731, avec 36 occurrences de codes absents du TRAIN. En 2019 TIME 49,358. MAX et JOINT mêmes décisions sur les deux fenêtres (zéro bascule) ; DISP récent 55,674.
- ETH récent TIME 57,386 vs COUNT 57,356, borne −2,067 et OLD 57,317. XRP MAX2019 58,590, borne −1,813 vsLAST58,100, récent 56,522 vs56,684. LTC TIME et OLD mêmes décisions sur les deux fenêtres (zéro bascule) malgré 87/176 codes distincts, rotation récente 53,995 vs TIME52,622 et LAST53,245. 
- Les 287/299/145 états BTC récents de synchronisation exacte/dispersion modérée/forte ne correspondent pas à un signal directionnel validé. Aucun des nouveaux bras ne dépasse LAST avec borne strictement positive ; ne pas retuner les bornes, le rang ou le retard. Aucun transport/60%, réserve fermée, aucun conseil ou rentabilité. Les actifs ne sont pas indépendants. CUT/TWIN non reproduits sur les origines exactes.

[Code](run.py) et [métriques](metrics.json) agrégées. Commande : `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Le code vérifie empreintes et bornes UTC. Aucun prix, poids ou résultat individuel publié.
