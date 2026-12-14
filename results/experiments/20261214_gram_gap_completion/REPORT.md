# GRAM · Le premier contact ne remplit pas toujours le saut

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Sur 46 656 suites de six pas, 45 114 activent un saut de record et **6 694** remplissent tous les niveaux avant de sortir (14,84 % des activations). 37 086 activations échouent par sortie avant remplissage, 1 334 restent ouvertes à la fin. Le premier contact interne survient 12 930 fois et l’ancien bord est revisité 9 812 fois (les témoins ne sont pas emboîtés). Dans 1 912 fermetures à deux niveaux internes, le premier contact est plus tôt que le remplissage complet. À front identique, 5 070 signes sont opposés à celui du saut initial. Les 279 936 vérifications de préfixe et tous les miroirs passent.

Les suites `+1,−2,−3,−3,−3,−3` et `−2,+1,−3,−3,−3,−3` ont même sac de pas, mais seule la seconde ferme. Pour transférer, quantifier ±1/2/3 en TRAIN, distinguer la non-activation et l’échec avant fermeture, puis comparer au premier contact et au retour au bord sur le même support. Aucun BTC ni fit ni réserve. Rejeu : `node check.js`.