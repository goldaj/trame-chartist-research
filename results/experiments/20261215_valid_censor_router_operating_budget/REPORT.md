# VALID · Où doit se situer un routeur CENSOR pour viser 60 % ?

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). L’oracle H+1 peut atteindre 74,04 % en 2020 et 70,66 % en 2021 dans le pilote CENSOR. Ça ne veut pas dire qu’un routeur légèrement supérieur au hasard suffit.

| Fraction des désaccords nuisibles activés (pondérée) | Réparables à activer, 2020 | Réparables à activer, 2021 |
|---|---:|---:|
| 0 % | 18,42 % | 36,76 % |
| 10 % | 30,63 % | 47,52 % |
| 20 % | 42,85 % | 58,28 % |
| 30 % | 55,06 % | 69,04 % |
| 50 % | 79,48 % | 90,55 % |

**Exemple :** un routeur qui capte la moitié des bonnes bascules peut tolérer 25,86 % des mauvaises en 2020, mais seulement **12,31 %** en 2021. Les contre-exemples ont plus de poids que les corrections possibles dans les deux années ; une bascule uniforme à probabilité positive dégrade le score en espérance. Suivre systématiquement le désaccord redonne 53,02 % puis 52,53 %. Ces frontières sont exactes pour ces métriques agrégées, pas des seuils optimisés, une prévision, ni des garanties hors échantillon.

Pour un prochain routeur déjà gelé, publier son point (bonnes bascules captées, mauvaises déclenchées) et une bande appariée par blocs. Le comparer à la frontière de chaque année sans sélectionner son seuil dessus. Le même diagnostic s’applique à d’autres menus si un choix alternatif causal est fixé et qu’on mesure ses masses propres. Rejeu : `node check.cjs ../20261214_valid_h1_censor_categorical_scope/metrics.json`.
