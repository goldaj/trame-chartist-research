# D1-1188 · Consensus ternaire

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ternary_median_consensus_d1_1188.py). Port de [H1-1289](../20261211_s3r_exotic_ternary_median_consensus/REPORT.md), sans nouvelle règle canonique. Précontrôle UTC sur trois dates et deux calculs identiques. Fin des entrées à t−2 jours, sans réserve.

- 1 826 jours ; **91 fermetures**, 71 TRAIN 2013–16. TRAIN 2015–16 n'a que 34 fermetures et ne déclenche pas l'ajustement du candidat.
- Candidat **54,063 %** contre **54,521 %** pour TWIN, Δ −0,458 point ; intervalle 95 % apparié [−1,683;+0,774] point. Brier 0,247658 contre 0,247736, sans avantage de direction établi.
- Même score équilibré avec racine seule ou arbre fixe ; sans racine ou à durée seule 54,114 %. Sur le masque de fermeture, candidat 54,631 %, contre 54,741 % pour la durée et l'histogramme. Le +0,220 point brut de ce témoin n'est pas une validation du token.

[Métriques](metrics.json). Aucun candidat promu.
