# GRAM · Retoucher la corde après coup modifie presque la moitié des frontières

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et contre-exemples](metrics.json). 65 536 mots synthétiques, calcul entier exact au seuil 1/8. Seule la pente change : la pente future remplace la pente connaissable du préfixe. L’amplitude de normalisation et les points testés restent identiques.

- Le parseur causal émet 48 084 fois ; le témoin qui redessine l’historique, 31 532.
- Sur la grille entière, le témoin **efface 17 482** fronts, en invente 930, en avance 11 996 et en retarde 2 354 : **32 762 / 65 536 frontières diffèrent (49,99 %)**, en incluant présence vs absence.
- Parmi les 16 252 fronts de même longueur, 2 752 (**16,93 %**) inversent strictement le déséquilibre. Exemple : `[-2,-2,-1,1,1,-2,-2,-2]` ferme à six dans les deux bras, avec des signes opposés. Les tokens causaux, eux, sont reproductibles à leur propre préfixe dans tous les cas.

Ne pas comparer des modèles si l’un reçoit des tokens recalculés à la fin de la fenêtre et l’autre des tokens figés à leur émission. Le taux de discordance porte sur une grille synthétique, pas sur le BTC ni sur un avantage de précision. Rejeu `python check.py`.
