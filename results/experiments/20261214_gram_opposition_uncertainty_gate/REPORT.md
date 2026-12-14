# GRAM · Traverser une lettre incertaine crée un autre mot

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 65 536 suites synthétiques de deux axes. Quand chaque axe doit franchir une marge stricte autour de zéro, **1 470** fronts subsistent contre **19 968** sans marge ; 222 sont reculés dans le temps. Autoriser exactement un pas incertain à traverser porte le total à **2 190**.

Le témoin tolérant ajoute 720 fermetures à la règle certifiée, mais **288** de ces mots n’avaient même pas de fermeture à la règle exacte. Exemple : `(-2,-2), (-2,+2), (-2,-1), (+2,-2)`. Les lettres opposées des positions 2 et 4 ne sont pas adjacentes ; ces deux bras ne visent pas le même événement. Quand les deux émettent au même instant, leur dernier signe reste identique. Les préfixes ont été contrôlés.

Usage pour TRAME : si l’on remplace l’adjacence par une tolérance, garder l’incertitude et l’intervalle réel dans le token, et comparer à durée appariée. Le choix de la marge ci-dessus est synthétique, il ne mesure ni bruit de marché ni gain BTC. `python check.py`.
