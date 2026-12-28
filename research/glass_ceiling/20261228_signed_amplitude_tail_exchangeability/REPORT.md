# Nul exact par histogramme — queues d'amplitude signées

**Résultat synthétique : TAIL est symétrique conditionnellement à l'histogramme, REST ne l'est généralement pas.** [Protocole](PROTOCOL.md) gelé dans `eb6b39ee9e728b06f075c310eedcc90c15b9cc4c`, [code](run.js), [agrégats](metrics.json). 10 125 compositions de groupes pour n=16, poids multinomiaux représentent exactement 43 046 721 mots. Parité brute sur 6561 mots n=8; 540 compositions.

| n / k | Affectations | Histogrammes | Ambigus | REST asymétrique | Cellules légales BAG/TAIL/REST |
|---|---:|---:|---:|---:|---:|
| 8 / 2 | 6561 | 45 | 42 | 34 | 27/27 |
| 16 / 4 | 43046721 | 153 | 150 | 140 | 27/27 |

Pour histogramme fixé, échange des deux groupes de taille k conserve chaque masse et transforme H−L en L−H. Donc P(TAIL=−1)=P(TAIL=+1). REST compare H/k à S/n : sous affectation uniforme, E(nH−kS)=0, mais **le signe n'est pas forcément équilibré**. Exemple synthétique n=16 : quinze +1 et un 0. Le zéro tombe dans H avec probabilité 4/16, REST négatif; sinon 12/16 REST positif. TAIL négatif/zero/positif a 4/8/4 affectations. Le signe REST peut donc être fortement orienté par la composition, sans liaison signe–module. La moyenne nulle ne garantit pas une médiane nulle.

Les 27 cellules jointes sont possibles dans l'alphabet ternaire, mais à histogramme fixé leur support varie. Il faut comparer le contraste au nul conditionnel aux comptes et préserver l'appariement ou le casser explicitement; une symétrie globale ne suffit pas. Ce diagnostic ne mesure pas la fréquence de ces états, ni une relation prédictive sur BTC, ni une p-valeur de marché; il repose sur une affectation uniforme conditionnelle synthétique. Aucun prix lu, aucun ajuste­ment, aucune réserve.
