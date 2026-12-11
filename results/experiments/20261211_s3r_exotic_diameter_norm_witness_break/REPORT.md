# H1-1293 · Première rupture du diamètre commun

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/diameter_norm_witness_break_h1_1293.py). Deux replays identiques sur 43 800 origines, **64 fermetures** (0,15 %), 56 TRAIN long, 26 TRAIN court. Le seuil 40 autorise le premier ajustement mais pas le second pour ce candidat.

- **55,720 %** contre **55,714 %** CUT, +0,006 point ; IC95 % apparié [−0,085;+0,101] point. Brier 0,245644 contre 0,245642 ; pas de gain établi.
- Les décisions de direction sur toute la grille sont identiques à l'histogramme seul, à la durée seule et au token sans marque d'orientation (les probabilités ne sont pas identiques). Sur les fermetures routées, une seule direction change contre CUT et le score descend à 55,712 % ; même décision que la durée.
- Norme max en contrôle 55,713 %, simple hausse euclidienne 55,646 %, hausse simultanée 55,681 %. Enrichissement combinatoire distinct mais aucune valeur prédictive démontrée. Réserve fermée.

[Métriques](metrics.json).
