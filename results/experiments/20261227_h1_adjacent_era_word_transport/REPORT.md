# Transfert temporel rapproché du mot H+1

[Protocole](PROTOCOL.md) gelé au commit 47ba1fcf06c06d6d99077f50ec142c0095b0840f. 15 fits/rejeux, fixtures PASS et 16 hashes. TRAIN 2018 8751, août–sept 2019 1455, effectifs égaux 1454, TEST nov–déc 1455. BA en %.

| TRAIN | N | LAST | BAG | WORD | WORD NLL équilibrée |
|---|---:|---:|---:|---:|---:|
| FULL18 | 8751 | 57.119 | 54.415 | 53.724 | 0.69936 |
| OLD-REC | 1454 | 57.119 | 54.415 | 51.121 | 0.85076 |
| NEW-REC | 1454 | 57.119 | 52.718 | 50.308 | 0.90480 |
| MIX | 1454 | 57.119 | 54.415 | 52.268 | 0.88906 |
| FULLPLUS | 10206 | 57.119 | 54.415 | 53.695 | 0.69585 |

LAST exact 57,119 % sur toutes les versions. WORD plus proche (NEW-REC) **50,308 %** vs OLD-REC51,121 % à même taille, FULL18 53,724 %, FULLPLUS53,695 %. La proximité temporelle ne résout pas la fragilité du mot riche ; même ajout des 1455 heures récentes à l'historique ne change pas la conclusion. NLL WORD FULLPLUS .69585 vs .69936 FULL18 mais direction toujours sous LAST. Les 1455 TEST sont déjà explorés ; ce n'est pas une validation indépendante ni effet causal de récence. Pas de modification des règles ou choix après résultats. [Agrégats](metrics.json), [code](run.py), pas CUT apparié, réserve fermée, aucune promotion.
