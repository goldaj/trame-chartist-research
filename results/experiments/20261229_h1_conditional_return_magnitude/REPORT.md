# H+1 · Amplitude moyenne par signe : aucune nouvelle décision

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Transfert du [test J1](../20261229_d1_conditional_return_magnitude/REPORT.md), sans retuner le résultat négatif quotidien. 70/70 BA parent reproduites exactement à 10⁻¹², 14 nouvelles (sept bras × deux fenêtres), 16 SHA, 27 082 fixtures, 364 préfixes, deux replays identiques 2,793/2,622 s, SHA-256 de la sortie native `7a855a5453041280b1f5027b7cc125634d9dd926f21c0e71506f22459d4c0aa5`. Même TRAIN/CAL/TEST, aucune interpolation de trou, graines et bandes de bootstrap inchangées.

| Fenêtre | LAST et les sept bras % | Borne absolue % | Codes moyenne≠rotation / retard / médiane | Classe absente | Décisions changées vs LAST |
|---|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 52,848 | 700 / 690 / 266 | 2 | 0/1 335 |
| 2019NovDec | 57,019 | 54,691 | 681 / 644 / 246 | 0 | 0/1 335 |

**Tous les sept bras reproduisent exactement LAST sur les 2 670 heures**, 0R0D dans les deux classes. Les vrais codes diffèrent de leur rotation sur 700/681 origines et du retard sur 690/644 ; ils ne changent pourtant aucune décision. Les huit dernières heures ne constituent pas huit jours, et retarder de sept barres n'équivaudrait pas au délai quotidien. Le test J1 avait 228 bascules toutes dans le même sens, autant de réparations que de dommages et une baisse de BA : ici, ce n'est pas ce biais qui domine mais l'inactivité intégrale du décodeur. 0/14 bornes positives LAST, 0/14 nominales ≥60 %, 0/14 bornes positives vs COUNT. Le caractère distinct du token n'est pas un gain prédictif ; ne pas multiplier les variantes de ce code pour rechercher artificiellement un effet. Aucune réserve ni donnée par origine publiée, aucun résultat financier.
