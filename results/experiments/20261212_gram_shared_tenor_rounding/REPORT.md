# GRAM — L’incertitude d’un pivot partagé doit être calculée une seule fois

Les deux écarts d’interpolation partagent le même **10 ans**. Quand on les soustrait, son coefficient devient **+0,1** (au lieu de traiter séparément −0,4 puis +0,5). Le calcul exact des **32 coins** donne une demi-largeur de **1,6 pb** pour la différence sous erreur ±0,5 pb par observation, contre **2,0 pb** avec deux intervalles artificiellement indépendants.

Sur les maturités [0,2,3,3,5] illustratives, la différence vaut +1,8 pb. L’enveloppe partagée est [+0,2 ; +3,4], donc signe strictement positif, tandis que l’enveloppe indépendante est [−0,2 ; +3,8]. Ajouter la même constante à chaque maturité annule l’erreur dans les deux résidus. Cette règle est un moyen de créer un token déterminé/ambigu sous incertitude **connue**, pas une preuve de meilleur pouvoir prédictif ni de précision historique des TIPS. Une divergence entre méthodologies du Trésor n’est notamment pas un simple arrondi indépendant.

[Protocole](PROTOCOL.md), `node check.js`, aucun marché ou score.
