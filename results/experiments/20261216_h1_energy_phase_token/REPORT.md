# H+1 — La concentration des mouvements aide à estimer l'amplitude, pas leur emplacement
Sur deux lots chronologiques de **17 519 heures** (2018–19 puis 2020–21), après 8 760 observations de 2017, ajouter au ratio d'échelle la concentration des déplacements sur les 24 dernières heures donne :

| Lot | Ratio seul : tokens exacts / Brier | Avec concentration : tokens exacts / Brier | Écart Brier, intervalle descriptif à 95 % par blocs |
|---|---:|---:|---:|
| 2018–19 | 27,26 % / 0,206565 | **27,97 % / 0,205729** | −0,001398 à −0,000282 |
| 2020–21 | 27,72 % / 0,205063 | **28,60 % / 0,204099** | −0,001483 à −0,000424 |

Résultats en ligne prévision–notation–apprentissage, cibles communes et coupures figées en 2017. Le Brier baisse de **0,40 % et 0,47 %** par rapport au ratio seul. Les versions figées montrent un écart plus faible, incertain sur le premier lot. En revanche, ajouter où se situe le pic de variation dans la fenêtre fait moins bien que la concentration seule sur le Brier des deux lots ; le décalage indépendant des phases fait même légèrement mieux sur les probabilités. Ces résultats ne modifient aucune décision CUT (57,27 % et 55,31 % de direction sur ces lots). Étape suivante : contrôler si le gain de concentration se retrouve sur une autre place et avec une normalisation par rang, sans ouvrir la réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats détaillés](results.json).
