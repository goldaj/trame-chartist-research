# H+1 · Les retours alternés redécoupent 92 % des fenêtres sans mieux prévoir

Transfert de [l’automate GRAM](../20261215_gram_alternation_state_quotient/REPORT.md) sur 36 bougies M5 Bitstamp, terminant t−1h. Le découpage diffère de la coupe fixe dans 8 051/8 760 fenêtres en 2020 et 8 080/8 759 en 2021. Malgré ce vrai changement de frontières, il ne dépasse pas CUT et dégrade le Brier par rapport au même modèle sans la coupe. Le témoin à longueurs identiques réécrit les seules valeurs du motif sur une fenêtre déjà close, pas sa future date d’émission.

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Base (rendements et signes) | 56,716 % | 53,997 % |
| Coupe adaptative au retour alterné | 56,777 % | 53,724 % |
| Coupe fixe à huit | 56,937 % | 53,928 % |
| Témoin à longueurs identiques, signes réordonnés | 56,821 % | 53,905 % |

Le candidat change réellement 116 puis 146 décisions face à CUT : en 2021, 69 réparations et 77 dommages, IC hebdomadaire apparié [−0,352 ; +0,177] pp. Le témoin avec mêmes longueurs et signes réordonnés est meilleur en BA et en Brier les deux années. Aucune variante retenue. La coupe peut néanmoins être utile pour coder des formes dont le retour dépend des alternances; le test n'évalue pas toutes les sorties de l'automate.

[Protocole](PROTOCOL.md) fixé au commit `07fc1d5138b7c4902a31600ad14e8cd96f88d624`. 8 755 origines TRAIN 2019; validation 2020/21 intégralement couverte. Mutation d’une bougie t, lacune et collision du parseur vérifiées. `python check.py <Bitstamp-M1> <CUT> ../20261215_h1_trade_size_regime/check.py`, [comptes](metrics.json), [code](check.py). Réserve fermée.