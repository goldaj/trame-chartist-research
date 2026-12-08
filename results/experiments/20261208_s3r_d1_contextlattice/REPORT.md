# D1-624 CONTEXTLATTICE — le passé quotidien choisit la longueur de lecture

**Le choix adaptatif bat les témoins « marges seules » et « rang inversé », mais pas TWIN.** Sur 1 706 jours ajustés, le dernier rendement quotidien est classé parmi les cinq derniers, sans chevaucher la fenêtre horaire. La règle choisit 4 h sur 662 jours, 8 h sur 705 et 16 h sur 339. C'est le rang de l'amplitude du rendement net journalier, non une mesure de volatilité réalisée intrajournalière. Les ex aequo prennent un rang moyen ; seuils 2 et 4.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Marges seules | 52,241 % | 0,248071 | 111 / 149 |
| Rang inversé | 52,038 % | 0,248022 | 118 / 161 |
| Alternance calendrier | 52,445 % | 0,248125 | 112 / 147 |
| 8 h fixes | 52,572 % | 0,248131 | 116 / 148 |
| Longueur adaptative | 53,207 % | 0,248051 | 119 / 140 |

1 826 jours communs. Écart vs marges +0,966 point, IC mensuel 95 % [+0,288 ; +1,723] ; vs rang inversé +1,170 [+0,252 ; +2,082] ; bornes inférieures corrigées +0,153 et +0,052 point. Écart vs 8 h fixes +0,636 [−0,038 ; +1,340], et vs TWIN −1,313 [−3,156 ; +0,616]. L'inversion échange les effectifs de 4h et 16h, ce contrôle n'apparie pas les nombres par longueur. Le gain n'est pas établi face au témoin fixe ; le résultat favorable contre les autres témoins ne valide pas une règle d'arbitrage exploitable.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/contextlattice_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.contextlattice_d1 sortie`. Vérifié : fenêtres disjointes, égalités, barre manquante, mutation postérieure. Replays 0,53 et 0,48 s, identiques octet pour octet. Pas de réserve 2022–26, ordres, rentabilité ou prochain symbole mesuré.