# WORLD — La prévision propre des pairs se réduit à une inversion de leurs signes sur DEV

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](METRICS.json). 16 SHA, quatre actifs Bitstamp, 512 fixtures binaires et 3 584 comparaisons de préfixe, deux replays JSON identiques SHA-256 `d460abab46f7c3d8b7a3d1a3f6da51e8e86f33dfe5bb83de861e72ab1a84ce3f`. 64 évaluations (8 bras × 4 cibles × 2 fenêtres). Chaque pair prédit son propre signe à t+1 avec transitions achevées jusqu'à t ; jamais le vrai signe futur du pair, ni sa fiabilité face à la cible.

| Cible/fenêtre | N | Bras | BA % | Borne inf. vs COUNT (pp) | R/H vs COUNT | Borne inf. vs LAST (pp) |
|---|---:|---|---:|---:|---:|---:|
| BTC 2019 | 365 | LAST | 51,005 | -2,941 | 7/10 | 0,000 |
| BTC 2019 | 365 | COUNT | 51,968 | 0,000 | 0/0 | -0,964 |
| BTC 2019 | 365 | FORECAST | 51,968 | 0,000 | 0/0 | -0,964 |
| BTC 2019 | 365 | SOFT | 51,005 | -2,941 | 7/10 | 0,000 |
| BTC 2019 | 365 | JOINT | 51,968 | 0,000 | 0/0 | -0,964 |
| BTC 2019 | 365 | JOINTSOFT | 51,968 | 0,000 | 0/0 | -0,964 |
| BTC 2019 | 365 | LAG | 51,289 | -3,840 | 24/25 | -2,893 |
| BTC 2019 | 365 | UNCOND | 51,005 | -2,941 | 7/10 | 0,000 |
| BTC 2020–21 | 731 | LAST | 57,362 | -2,707 | 6/16 | 0,000 |
| BTC 2020–21 | 731 | COUNT | 59,011 | 0,000 | 0/0 | 0,677 |
| BTC 2020–21 | 731 | FORECAST | 59,011 | 0,000 | 0/0 | 0,677 |
| BTC 2020–21 | 731 | SOFT | 57,362 | -2,707 | 6/16 | 0,000 |
| BTC 2020–21 | 731 | JOINT | 59,011 | 0,000 | 0/0 | 0,677 |
| BTC 2020–21 | 731 | JOINTSOFT | 59,011 | 0,000 | 0/0 | 0,677 |
| BTC 2020–21 | 731 | LAG | 58,796 | -2,625 | 51/49 | -0,991 |
| BTC 2020–21 | 731 | UNCOND | 57,362 | -2,707 | 6/16 | 0,000 |
| ETH 2019 | 365 | LAST | 56,510 | -0,351 | 50/40 | 0,000 |
| ETH 2019 | 365 | COUNT | 53,396 | 0,000 | 0/0 | -6,928 |
| ETH 2019 | 365 | FORECAST | 54,335 | -1,216 | 21/19 | -4,494 |
| ETH 2019 | 365 | SOFT | 53,914 | -2,047 | 22/21 | -5,475 |
| ETH 2019 | 365 | JOINT | 53,396 | 0,000 | 0/0 | -6,928 |
| ETH 2019 | 365 | JOINTSOFT | 52,906 | -1,330 | 2/4 | -7,196 |
| ETH 2019 | 365 | LAG | 55,229 | -3,068 | 69/60 | -4,527 |
| ETH 2019 | 365 | UNCOND | 52,399 | -4,650 | 68/68 | -7,642 |
| ETH 2020–21 | 731 | LAST | 55,271 | -1,309 | 14/19 | 0,000 |
| ETH 2020–21 | 731 | COUNT | 55,506 | 0,000 | 0/0 | -0,750 |
| ETH 2020–21 | 731 | FORECAST | 55,506 | 0,000 | 0/0 | -0,750 |
| ETH 2020–21 | 731 | SOFT | 55,271 | -1,309 | 14/19 | 0,000 |
| ETH 2020–21 | 731 | JOINT | 55,506 | 0,000 | 0/0 | -0,750 |
| ETH 2020–21 | 731 | JOINTSOFT | 55,258 | -0,531 | 0/2 | -1,045 |
| ETH 2020–21 | 731 | LAG | 55,271 | -1,309 | 14/19 | 0,000 |
| ETH 2020–21 | 731 | UNCOND | 55,271 | -1,309 | 14/19 | 0,000 |
| XRP 2019 | 365 | LAST | 58,100 | -1,458 | 26/23 | 0,000 |
| XRP 2019 | 365 | COUNT | 56,689 | 0,000 | 0/0 | -3,940 |
| XRP 2019 | 365 | FORECAST | 56,689 | 0,000 | 0/0 | -3,940 |
| XRP 2019 | 365 | SOFT | 57,345 | -0,466 | 6/3 | -2,756 |
| XRP 2019 | 365 | JOINT | 56,267 | -3,159 | 19/18 | -5,063 |
| XRP 2019 | 365 | JOINTSOFT | 56,689 | 0,000 | 0/0 | -3,940 |
| XRP 2019 | 365 | LAG | 58,718 | -3,538 | 53/42 | -4,050 |
| XRP 2019 | 365 | UNCOND | 53,062 | -7,756 | 68/92 | -8,375 |
| XRP 2020–21 | 731 | LAST | 56,684 | -2,435 | 54/55 | 0,000 |
| XRP 2020–21 | 731 | COUNT | 57,029 | 0,000 | 0/0 | -2,167 |
| XRP 2020–21 | 731 | FORECAST | 57,538 | -0,503 | 14/9 | -1,760 |
| XRP 2020–21 | 731 | SOFT | 57,538 | -0,503 | 14/9 | -1,760 |
| XRP 2020–21 | 731 | JOINT | 57,538 | -0,503 | 14/9 | -1,760 |
| XRP 2020–21 | 731 | JOINTSOFT | 57,029 | 0,000 | 0/0 | -2,167 |
| XRP 2020–21 | 731 | LAG | 54,203 | -5,626 | 88/116 | -5,137 |
| XRP 2020–21 | 731 | UNCOND | 54,875 | -4,618 | 92/116 | -3,947 |
| LTC 2019 | 365 | LAST | 53,709 | -4,063 | 38/41 | 0,000 |
| LTC 2019 | 365 | COUNT | 54,332 | 0,000 | 0/0 | -2,838 |
| LTC 2019 | 365 | FORECAST | 53,086 | -3,312 | 14/19 | -2,515 |
| LTC 2019 | 365 | SOFT | 53,311 | -4,001 | 21/25 | -1,902 |
| LTC 2019 | 365 | JOINT | 53,086 | -3,312 | 14/19 | -2,515 |
| LTC 2019 | 365 | JOINTSOFT | 54,332 | 0,000 | 0/0 | -2,838 |
| LTC 2019 | 365 | LAG | 53,709 | -4,063 | 38/41 | 0,000 |
| LTC 2019 | 365 | UNCOND | 48,971 | -9,186 | 82/104 | -7,848 |
| LTC 2020–21 | 731 | LAST | 53,245 | -0,244 | 82/67 | 0,000 |
| LTC 2020–21 | 731 | COUNT | 51,533 | 0,000 | 0/0 | -3,871 |
| LTC 2020–21 | 731 | FORECAST | 54,245 | 0,949 | 65/43 | -0,924 |
| LTC 2020–21 | 731 | SOFT | 54,245 | 0,949 | 65/43 | -0,924 |
| LTC 2020–21 | 731 | JOINT | 51,533 | 0,000 | 0/0 | -3,871 |
| LTC 2020–21 | 731 | JOINTSOFT | 51,533 | 0,000 | 0/0 | -3,871 |
| LTC 2020–21 | 731 | LAG | 53,669 | -0,307 | 97/76 | -1,097 |
| LTC 2020–21 | 731 | UNCOND | 53,245 | -0,244 | 82/67 | 0,000 |

## Diagnostic d’alias après résultat (sans nouvel ajustement)

Le nombre prévu diffère du nombre actuel sur toutes les origines DEV. Cela ne signifie pas une information indépendante : [audit post-hoc](audit_alias.py) établit que chaque prévision dure est précisément l'inverse du signe courant de chaque pair dans les huit fenêtres, donc FORECAST=3−COUNT (hors conditionnement LAST) à toutes les origines DEV. Sur TRAIN, le démarrage de l'estimation a quelques exceptions :

| Cible | TRAIN pré-2019 | TRAIN pré-2020 | DEV 2019 | DEV 2020/21 |
|---|---:|---:|---:|---:|
| BTC | 299/326 | 664/691 | 365/365 | 731/731 |
| ETH | 324/326 | 689/691 | 365/365 | 731/731 |
| XRP | 297/326 | 662/691 | 365/365 | 731/731 |
| LTC | 297/326 | 662/691 | 365/365 | 731/731 |

Ainsi la variation de scores FORECAST/COUNT peut venir des rares différences historiques dans TRAIN et du lissage, pas d'une nouvelle variable dure en DEV. BTC : FORECAST, JOINT et JOINTSOFT reproduisent COUNT dans les deux fenêtres (51,968 % puis 59,011 %), malgré 365/731 votes différents. LTC récent FORECAST54,245 % vsCOUNT51,533 % (65R43H, borne +0,949 pp), mais vsLAST53,245 % borne −0,924 ; 2019 FORECAST53,086 % perd contreCOUNT54,332 %. Le vote soft aussi reste non transporté. LAG BTC récent 58,796 %, borne −2,625 pp vsCOUNT. Aucun candidat n'atteint les critères. Ne pas traiter l'inversion mécanique comme un enrichissement de token ; la vraie nouveauté possible serait une probabilité calibrée ou un changement de régime validé, pas simplement un vote renommé. Aucun retuning, réserve fermée, TWIN gelé descriptif, aucune conclusion financière.
