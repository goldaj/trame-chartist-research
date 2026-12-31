# Multi-actifs · Feedback d'amplitude à même état

[Protocole](PROTOCOL.md) fixé à `f25a4c1a3298853a1eeab1cc455d8ec9b0de6845`; [code](check.py), [agrégats](metrics.json). 64 scores,16 SHA,188 préfixes des caractéristiques;64 préfixes de décisions et mutations de première étiquette,32 égalités initiales. Deux exécutions .685/.574 s identiques SHA256 `ac430f9e7312ac00f5109cd67aec457e03d3bb11f970e1187bacf9266d6c23a2`.

| Actif période | FREQ gel | FREQ online | LOCAL gel | LOCAL online | PEER gel | PEER online | LAG gel | LAG online |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 0.191810 | 0.189967 | 0.186850 | 0.184675 | 0.190213 | 0.189698 | 0.193012 | 0.191041 |
| BTC 2020–2021 | 0.197073 | 0.196630 | 0.205985 | 0.199623 | 0.197881 | 0.195834 | 0.196324 | 0.196516 |
| ETH 2019–2019 | 0.182060 | 0.176956 | 0.179177 | 0.176158 | 0.179115 | 0.175214 | 0.179449 | 0.175324 |
| ETH 2020–2021 | 0.187265 | 0.186990 | 0.187542 | 0.186472 | 0.187014 | 0.186691 | 0.190071 | 0.188342 |
| XRP 2019–2019 | 0.187795 | 0.174121 | 0.174475 | 0.164193 | 0.182642 | 0.168980 | 0.188543 | 0.173860 |
| XRP 2020–2021 | 0.195603 | 0.195040 | 0.187933 | 0.186075 | 0.193910 | 0.192623 | 0.195875 | 0.194463 |
| LTC 2019–2019 | 0.189864 | 0.186823 | 0.187176 | 0.184789 | 0.186438 | 0.184032 | 0.189292 | 0.186980 |
| LTC 2020–2021 | 0.201009 | 0.200315 | 0.202907 | 0.199649 | 0.204139 | 0.201203 | 0.201323 | 0.200371 |

BTC récent PEER .197881→.195834, borne +.000392, mais vs fréquence online .196630 la borne −.002652 ; token conjoint18,057 vs18,741%. LOCAL .205985→.199623, gain de feedback borne+.004419, encore sous fréquence. **XRP** LOCAL online .164193 (2019), .186075 (2020–21), vs fréquence online .174121/.195040, bornes +.004570/+ .003899. Taux conjoint18,630 vs16,438 et17,237 vs13,953, direction identique. PEER aussi bat fréquence XRP en 2019/2020–21 (bornes+.001634/+.000282) mais taux conjoint récent12,449% inférieur à13,953%. Les bornes du retard face à PEER sont toutes négatives : cela ne donne pas les bornes inverses, aucune preuve d'un effet réel face à retard. 19/32 comparaisons feedback à initialisation égale positives; 4/16 LOCAL, 3/16 PEER et 0/16 LAG contre fréquence même politique, tous gains local/peer situés chez XRP. Ce n'est pas une validation BTC ou une indépendance des deux périodes; direction fixe, réserve fermée.
