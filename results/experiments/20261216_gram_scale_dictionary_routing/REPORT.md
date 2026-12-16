# GRAM — Apprendre quand transférer ou repartir de zéro

Simulation uniquement. Le mélange mis à jour à chaque clôture réduit le Brier du mélange fixe dans les deux régimes préspécifiés : **0,38469 → 0,38364** si les transitions restent stables ; **0,52019 → 0,40243** si elles s'inversent. Dans le régime sans persistance, **0,79560 → 0,77046**. Le témoin à seize clôtures de retard donne respectivement 0,38400, 0,40653 et 0,77095 sur l'ensemble du test.

Dans les 32 premières sorties après inversion, le token physique exact passe de **9,38 %** (mélange égal) à **39,58 %** (retard) et **56,25 %** (mise à jour immédiate). Le compteur local seul, contrôlé précédemment, fait encore mieux : 59,38 % et Brier 0,59210 contre 0,61493 au mélange immédiat. Le routeur ne dépasse le meilleur composant d'aucune fixture sur le Brier total ; il réduit le coût d'un mauvais mélange sans identifier par avance le meilleur composant. En régime stable, précision de direction et token physique inchangés face à 50/50.

Le modèle ne connaît pas la nature du régime ; le changement d'échelle est toutefois observé exactement au même instant dans toutes les fixtures. Pas de score de marché, pas de test sur la réserve. Un futur essai réel doit inclure compteurs seuls et témoin retardé, sans déclarer un gain parce que le mélange 50/50 est mauvais.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Résultats complets](results.json).
