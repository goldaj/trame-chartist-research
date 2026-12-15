# VALID H+1 — Même avec les réponses, le menu de volume manque de couverture sur le lot récent

Les trois modèles de segmentation sont inchangés. Ils apportent **1 555** corrections rétrospectivement accessibles en 2018–19 et **259** en 2020–21. Respectivement **1 492 et 172** ne sont pas couvertes par la seule recalibration de la marge CUT. Le contenu adaptatif apporte 395 puis 71 corrections uniques au sein du menu.

| Précision équilibrée sur les mêmes 17 520 h par lot | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | 57,27 % | 55,31 % |
| Plafond avec réponses connues, menu de volume | 66,14 % | **56,81 %** |
| Règle applicable : au moins 2 des 3 experts contre CUT | 56,79 % | 55,24 % |
| Règle applicable : deux contenus contre CUT, marge pour CUT | 56,91 % | 55,27 % |

Le nombre d'erreurs théoriquement réparables chute d'environ 83 %. En 2020–21 il n'est pas possible d'atteindre 60 % **avec ce menu seul**, même en choisissant le bon expert à chaque heure après coup. Dans les deux lots, aucun des deux accords observables ne produit une amélioration démontrée. L'assemblage peut être utile à un menu plus large, mais il n'y a pas de raison de poursuivre la sélection de ces seuls experts pour viser 60 %. Ni nouvelle source ni réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
