# D1-202 — MESH : l'ordre prix–volume ne fait pas mieux que TWIN

Quatre champs comparent si le volume précède ou suit les mouvements de prix à une heure d'écart à l'intérieur d'une journée achevée. Dans la fixture, les deux témoins sont distincts et ne sont pas de simples inversions de signe.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| MESH | 54,3680 % | 0,247765 | 41 |
| Interaction symétrique | 53,5628 % | 0,247765 | 68 |
| Volume tourné de deux places | 53,7324 % | 0,247725 | 34 |

Écart vs TWIN −0,153 point, IC95 % [−0,997 ; +0,679] ; 1/5 années devant TWIN, 3/5 devant chacun des autres contrôles. Brier légèrement moins bon que celui de TWIN. La différence d'ordre ne prouve pas qu'une série cause l'autre et n'améliore pas ici la prévision.

1 826 clôtures 2017–21 ; fixture, changement d'échelle, prix/volumes futurs mutés, refus du trou, deux calculs CPU identiques. Protocole `3e63d9583db363b2f1ed66c2ba4e2edf09c45ad5`. Code `research/s3r_d1/mesh_d1_202.py` ; `python -m research.s3r_d1.mesh_d1_202 --out daily202`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
