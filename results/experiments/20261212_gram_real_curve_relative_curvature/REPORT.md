# GRAM — Deux courbes monotones peuvent avoir la même pente et une courbure différente

Sur **126 courbes monotones** artificielles à cinq maturités (dont cinq plates), **30 des 35 ancres** 5/10/30 admettent plusieurs paires de signes de courbure. Définir les écarts `y7 − (0,6 y5 + 0,4 y10)` et `y20 − 0,5(y10+y30)`, puis les diviser chacun par `y30−y5`, marqué neutre si nul. Le calcul est invariant à une translation et une multiplication par un facteur positif. Utiliser une moyenne naïve à 7 ans au lieu d’interpoler dans le temps change son signe dans 11 cas sur 126.

Additionner les deux courbures perd de l’information : **20** combinaisons ancres + somme correspondent à plusieurs paires distinctes. Témoin : [0,0,1,2,2] et [0,1,1,1,2] (taux des maturités dans l’ordre). Même 5, 10 et 30 ans, même somme, mais l’écart à 7 ans passe de négatif à positif et celui à 20 ans de positif à négatif. Garder les deux signes et amplitudes séparés.

Cela offre une alternative à l’[alphabet de pentes quasi constant](../20261212_d1_real_curve_hidden_bend/REPORT.md), pas un résultat de prévision. Il faudra qualifier la sensibilité à la méthode de calcul du Trésor et les heures de publication avant ajustement. [Protocole](PROTOCOL.md), `node check.js`.
