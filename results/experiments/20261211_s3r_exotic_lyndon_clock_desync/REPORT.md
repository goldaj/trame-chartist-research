# H1-1290 · Perte d’une horloge lexicographique

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/lyndon_clock_desync_h1_1290.py). Deux replays identiques sur 43 800 origines, 3 788 fermetures (8,65 %), 3 199 TRAIN long. Quand une seule horloge cesse d'avoir une frontière propre après accord, le token encode durée, position de l'accord, lettre finale et identité de l'horloge perdue. Pas de score pour la double divergence intérieure impossible.

- **55,707 % contre 55,714 %** CUT, −0,007 point ; intervalle 95 % apparié [−0,102;+0,090] point. Brier 0,245650 contre 0,245642.
- Dernière lettre seule au même score équilibré à l'arrondi ; retirer l'identité ou ne la garder que si les deux bits de la lettre sont hauts donne 55,705 %. Sur le masque de fermeture, candidat 55,708 %, durée 55,726 % ; aucun apport établi.
- L'ordre inversé atteint 55,741 % brut, mais l'intervalle de ce contrôle n'était pas la comparaison principale et aucun candidat n'est sélectionné sur MONITOR. Pas d'accès à la réserve.

[Métriques](metrics.json).
