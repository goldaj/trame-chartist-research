# H1-1254 — Capacité accrue sur une grammaire M1 gelée

Même origine, même représentation H1-1249, même ridge et régularisation. Passer de **11 à 77 colonnes** avec interactions quadratiques ramène la précision équilibrée de **55,631 %** (linéaire standardisé) à **55,438 %**. Différence appariée −0,193 point, IC [−0,326 ; −0,070]. Face à CUT **55,714 %**, −0,276 point, IC [−0,425 ; −0,125]. Le témoin quadratique fin fixe atteint 55,633 %, le témoin agrégé 55,578 %, tous sous la référence. Le nouveau modèle a changé 1 311 décisions contre CUT et dégrade aussi le Brier. L’augmentation de capacité sait résoudre la fixture XOR mais n’aide pas cette grammaire sur ces données. Ce résultat ne tranche pas pour une autre architecture, un horizon différent ou des entrées nouvelles.

43 800 origines, 14 299 fermetures comme H1-1249, pas de nouveau canon. Deux sorties identiques, réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](METRICS.json).
