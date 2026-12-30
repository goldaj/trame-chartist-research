# Rang transversal des variations de volume WORLD J+1

Protocole et code gelés avant résultats : [bf61b133b06230d415abc688b9b3e6ffbfee0b68](https://github.com/goldaj/trame-chartist-research/commit/bf61b133b06230d415abc688b9b3e6ffbfee0b68). Même panel, dates et entraînement initial que le [parent](../20261230_world_peer_volume_half_contrast/REPORT.md). Python 3.12.16, NumPy 2.3.5, CPU un thread. 16 hashes, 6 561 fixtures, 188 préfixes, 88/88 BA parent reproduites ; deux exécutions identiques 5,583/6,998 s. SHA256 des sorties originales Python 697a53f9ea93d21418e49dfc579d22fd36055a107e80137f90488e4420e00241. JSON publié agrégé équivalent (réencodé). Reproduction : python run.py répertoires annuels BTC18–19 BTC20–21 ETH18–19 ETH20–21 XRP LTC, dans cet ordre. Aucune valeur brute ni prévision par date publiée.

| Actif | Test | N | LAST | COUNT | XSEC | ROT | LAG7 | ADJ | ADJ-ROT | OWN-CHANGE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51,005 | 51,651 | 48,530 | 50,560 | 51,005 | 47,147 | 49,163 | 53,662 |
| BTC | 2020–2021 | 731 | 57,362 | 57,365 | 55,581 | 53,307 | 57,362 | 55,674 | 56,418 | 54,203 |
| ETH | 2019 | 365 | 56,510 | 52,652 | 52,288 | 56,510 | 54,328 | 54,914 | 52,228 | 54,111 |
| ETH | 2020–2021 | 731 | 55,271 | 57,356 | 51,098 | 55,271 | 52,408 | 52,535 | 49,525 | 52,616 |
| XRP | 2019 | 365 | 58,100 | 56,267 | 57,594 | 58,100 | 53,100 | 52,345 | 56,991 | 49,917 |
| XRP | 2020–2021 | 731 | 56,684 | 55,998 | 55,772 | 56,684 | 53,666 | 54,787 | 51,628 | 56,075 |
| LTC | 2019 | 365 | 53,709 | 54,557 | 52,793 | 53,506 | 53,228 | 51,306 | 54,482 | 49,895 |
| LTC | 2020–2021 | 731 | 53,245 | 51,372 | 52,090 | 52,077 | 53,629 | 53,588 | 52,526 | 50,775 |

**BTC** XSEC 2020–21 55,581 % contre LAST 57,362 %, borne −3,990 pp LAST/−4,515 COUNT, 42 réparations classe 1 et 47 dégâts classe 0. Appui 613/731 ; plafond rétrospectif appuyé 58,943 %, pas 60. Rotation 53,307 %, comparaison descriptive et non preuve d'un effet. ADJ 55,674 % contre rotation 56,418 %, 49 réparations classe 0/72 dégâts classe 1. OWN-CHANGE 2019 53,662 % contre LAST 51,005 %, borne LAST −0,816 et COUNT −1,884 ; 2020–21 54,203 % et borne LAST −5,059. LAG7 reproduit simplement LAST ses deux fenêtres. 

Le maximum de BA est **58,100 % XRP 2019**, XSEC-ROT alias exact de LAST. Le seul plafond appuyé ≥60 est XRP OWN-CHANGE 2019 : 60,513 % rétrospectif sur 299/365 appuyés, réel 49,917 %, 22 réparations classe 0/47 dégâts classe 1, borne LAST −11,431 pp. Son résultat récent 56,075 % reste sous LAST 56,684 %. Aucun meilleur score n'est transférable ni proche du critère de promotion.

48 nouveaux scores, 88 replays parents. 6 alias LAST, 0 borne positive LAST, une borne positive COUNT (ETH 2019 ROT, alias LAST), 0 les deux, 0 BA ≥60 %. Les positions transversales ne donnent donc pas de gain robuste ici. Ne pas retuner, aucun ordre, aucun conseil de placement. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json).
