# Spectre de majorité des pairs à horizons rétrospectifs J+1

64 ajustements, 355/720 origines TRAIN et 365/731 DEV, seize empreintes natives Bitstamp vérifiées, 256 fixtures de conservation de m1 et du compte par rotation. Deux exécutions identiques octet pour octet, SHA-256 `ff290810048ca0dec9f9b29c659fc1523cb1ce0b3f8608781bd5a0175205b08e`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Actif | DEV | LAST | COUNT | MAJ-COUNT | TURN | RUN | JOINT | ROT | LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 54,031 | 53,149 | 46,603 | 51,507 | 51,623 | 57,489 |
| ETH | 2019 | 56,510 | 53,396 | 57,284 | 55,423 | 52,004 | 53,286 | 54,168 | 56,432 |
| XRP | 2019 | 58,100 | 56,689 | 52,934 | 51,704 | 51,576 | 52,323 | 49,857 | 53,341 |
| LTC | 2019 | 53,709 | 53,724 | 56,749 | 54,249 | 51,832 | 52,432 | 53,041 | 52,958 |
| BTC | 2020–21 | 57,362 | 59,011 | 54,270 | 57,644 | 54,166 | 53,192 | 52,751 | 52,704 |
| ETH | 2020–21 | 55,271 | 55,506 | 52,329 | 56,501 | 55,424 | 54,816 | 53,711 | 53,530 |
| XRP | 2020–21 | 56,684 | 57,538 | 56,339 | 57,664 | 53,569 | 54,198 | 54,519 | 54,143 |
| LTC | 2020–21 | 53,245 | 51,533 | 50,859 | 54,315 | 53,227 | 53,335 | 52,975 | 51,019 |

BTC 2020/21 : TURN57,644 % contre COUNT59,011 %, 116 décisions différentes, borne −3,830 points ; JOINT53,192 %, borne −9,512 ; mots différents à ROT et au retard sur 354 et608 origines. En 2019, le retard LAG57,489 % est nominalement le meilleur, borne positive vs le LAST faible mais négative vs COUNT ; ne se transporte pas (52,704 % récemment). XRP TURN57,664 vs COUNT57,538, borne−2,865. LTC TURN54,315 vs LAST53,245, borne−2,253. Aucun avantage robuste ou transporté. 

Chaque m1 est exactement le vote majoritaire dérivé de COUNT ; les descriptions de durées plus anciennes ne sont pas huit labels, et le prior nominal de JOINT possède de nombreux états impossibles (quotient du spectre binaire déjà démontré). L'alphabet n'est pas retuné. Cohortes DEV réutilisées, aucun TWIN apparié, première réception non attestée ; pas de donnée brute, poids ni résultat individuel publié. Réserve fermée, aucune promotion.
