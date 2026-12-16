# H+1 — La coupe à mi-volume ne se transfère pas à la minute

Sur les mêmes **17 520** prévisions horaires BTC/USD, 8 756 heures d’amorce 2019, même décodeur avec 30 jours de mémoire et seuil CUT. La source minute est clôturée au moins une heure avant la prévision. Signes des déplacements des deux morceaux, coupure non publiée avant la fin de l’heure de source.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Coupe fixe à 30 minutes | 56,700 % | **54,133 %** |
| Coupe à mi-volume | 56,664 % | 53,764 % |
| Volume tourné de 20 min | **56,895 %** | 53,904 % |

Minute médiane de coupe 29 les deux ans ; quartiles 22–36 puis 23–35. Le token change par rapport à 30 minutes fixes dans 2 623 et 2 491 cas, et par rapport au volume tourné dans 2 993 et 2 836 cas. Cette différence est réelle au niveau du découpage mais n’améliore pas la direction dans ces lots. Écart à CUT : −0,166 point [−0,682 ; +0,359], puis −0,043 [−0,973 ; +1,031]. Brier légèrement meilleur en 2021, mais l’intervalle inclut zéro. Aucune promotion, CUT global inchangé.

Bougies minute épinglées par SHA et évaluées uniquement si l’heure est complète, mutation de la future étiquette et fixture du changement de coupe à prix inchangés. Rejeu CPU un fil : `python check.py parent.py loader.py`, [parent H1](../20261216_h1_minute_halves_vote/check.py) `e7f10f315261c42d0c0324501eac38d6bacb5002` et chargeur gelé `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
