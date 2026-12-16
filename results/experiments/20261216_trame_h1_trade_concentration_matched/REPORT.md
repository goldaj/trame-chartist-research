# BTC H+1 : concentration de taille, pas d’amélioration sur le panel apparié

[Protocole](PROTOCOL.md) · [Collecteur](fetch_matched.py) · [Code](run_matched.py) · [Agrégats et SHA-256](metrics.json)

Sur **80 heures communes** des 15 et 22 septembre 2020/2021, l’asymétrie de concentration des tailles atteint **65,506 %** de précision équilibrée contre **69,181 %** pour CUT (−3,675 points). Elle corrige 6 erreurs et en introduit 12. Le flux simple, le témoin non orienté et le témoin retardé ont les mêmes scores directionnels sur les deux lots, avec des probabilités différentes. Le Brier de l’asymétrie est 0,24066 contre 0,23045 pour CUT.

| Segment | Heures | CUT | Concentration orientée |
|---|---:|---:|---:|
| Septembre 2020 | 40 | 68,939 % | 63,131 % |
| Septembre 2021 | 40 | 68,667 % | 68,000 % |
| Ensemble | 80 | 69,181 % | 65,506 % |

Huit archives vérifiées, 89 345 257 octets et 5 879 644 transactions agrégées parcourues, sans rupture d’identifiant à l’intérieur des archives. 80 origines TRAIN et 80 MONITOR, seuil CUT original `p > prior`. L’intervalle apparié illustratif par jours du gain contre CUT est **[−11,251 ; +3,333] points** ; quatre jours test ne permettent pas une confirmation.

Le score élevé de CUT sur ce petit échantillon ne constitue pas un nouveau score global. Le filtrage initial par taille a contribué au choix des jours, ce qui empêche toute généralisation sans nouveau panel. Ce test n’établit aucun avantage des tailles de transactions agrégées sur le simple flux. Aucun accès à la réserve 2022–2026.