# H+1 — Modéliser l’amplitude sans couper le contexte en cases
Même historique BTC Bitstamp, même alphabet d’amplitudes et mêmes 17 519 heures par lot. Un décodeur ordinal continu avec **9 paramètres** (log-ratio, concentration et intercept, trois seuils) travaille sur les mêmes deux mesures que l’histogramme de référence. Après chaque prévision : score puis mise à jour. Aucun changement de CUT.

| Variante en ligne | Brier ordinal 2018–19 / 2020–21 | Exact 2018–19 / 2020–21 |
|---|---:|---:|
| Histogramme ratio × concentration | 0,205729 / 0,204099 | 27,97 % / 28,60 % |
| Continu, ratio seul | 0,206483 / 0,204877 | 27,62 % / 27,24 % |
| Continu linéaire, deux facteurs | **0,205690 / 0,203615** | **28,45 % / 28,65 %** |
| Continu quadratique, 18 paramètres | 0,208237 / 0,204809 | 27,80 % / 28,73 % |

Le linéaire en ligne fait légèrement mieux que l'histogramme sur les deux lots, **mais les intervalles appariés par semaines incluent zéro**. Le gain est plus net vis-à-vis du ratio seul ; un modèle plus riche n’améliore pas la perte. Ne pas extrapoler à la direction. Le linéaire figé n'est pas régulièrement meilleur que l'histogramme.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
