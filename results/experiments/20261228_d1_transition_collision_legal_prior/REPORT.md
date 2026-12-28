# Collision de transitions J+1 : support légal réduit sans modifier les décisions

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 78 évaluations, 42/42 BA nominales reproduites à 1e-12. 32 805 tests de mode, 262 440 contrôles de préfixe et 6 561 vérifications de l'identité de collision. Si DIRECTED ferme à la première paire répétée, les n−2 paires précédentes sont distinctes et la dernière ne fait pas augmenter ce compte : distinct = n−2. Si cap8 sans répétition, distinct = n−1. Sur 6 561 mots synthétiques ternaires, 432 finissent sans collision (fréquence combinatoire, pas fréquence du marché). La classe de nombre de paires est donc largement déterminée par durée, mais ne se réduit pas de la même façon pour les autres clocks ni le cap sans collision.

| Bras | Enveloppe légale sur 108 | BA nominale et légale 2020/21 |
|---|---:|---:|
| DIRECTED | 36 | 53,731 % |
| UNDIRECTED | 46 | 51,205 % |
| VERTEX | 24 | 49,582 % |
| FIX4 | 12 | 52,162 % |
| CLOCK-LAG | 84 | 52,971 % |
| TOKEN-LAG | 36 | 50,976 % |

**36/36 comparaisons légales/nominales sans aucune bascule de décision**, malgré la réduction de cellules admissibles. NLL diminue pour 31/36 comparaisons, augmente pour 5/36 ; déplacement maximal de probabilité 0,322645 point. Le témoin LAST 57,362 % reste supérieur en 2020/21. L'enveloppe projetée sur les deux signes de contexte est prudente et pas nécessairement minimale. Pas de preuve d'identité sur tout l'espace nominal, ni de gain causal, ni de promotion. Réserve 2022–2026 fermée, scores CUT/TWIN descriptifs non appariés.
