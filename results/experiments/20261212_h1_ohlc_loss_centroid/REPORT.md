# H+1 : localiser les pertes OHLC n’apporte pas de gain directionnel

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 43 800 origines appariées, 43 809 TRAIN, OHLCV Bitstamp. Six paires identiques entre bras ; le témoin permute les poids **avant** de calculer leur centre (pas les colonnes d’un même modèle). Contrôle de préfixe et largeur de matrices 4/6/7/7 réussite.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| CUT | 55.714 % | 0.245642 |
| shape | 55.543 % | 0.245837 |
| bag | 55.595 % | 0.245820 |
| real | 55.565 % | 0.245818 |
| scrambled | 55.595 % | 0.245820 |

**Conclusion.** L'ordre réel perd **0,030 point** face au sac et au centre permuté à la précision affichée (IC appariés par semaine [−0,100 ; +0,042] et [−0,103 ; +0,040]). Contre CUT : **−0,149 point** ([−0,379 ; +0,066]), 1 220 réparations et 1 243 nouvelles erreurs. Le petit avantage de Brier face au sac ne suffit pas : toujours pire que CUT. La fixture montre que le centre porte une information différente à histogramme constant, mais l'essai historique ne la valide pas pour la direction.

N’interpréter ni la précision équilibrée égale du sac et de la permutation comme identité des décisions, ni la différence de bornes comme trajectoire observée. Ne pas élargir le test par permutations recherchées sur MONITOR. Rejouer depuis la racine des données qualifiées sur un seul fil CPU. Réserve fermée.
