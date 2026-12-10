# D1-859 · BOWFLIP : un aller-retour inverse le déséquilibre d’aire

> **Erratum du 10 décembre :** le score ci-dessous est celui de la somme pondérée écrite au protocole, pas de l’aire trapézoïdale exacte. [Voir la distinction et son effet sur les frontières](../20261210_valid_bowflip_alias/REPORT.md). Aucun score n’a été modifié.

La frontière s’ouvre quand deux pas opposés laissent la même extrémité quantifiée, mais inversent le signe de l’aire entre chemin et corde. Le contrôle exhaustif sur 4 096 suites binaires sépare des suites de mêmes somme et extrémités, vérifie l’invariance à la réflexion et teste la modification du suffixe après chaque clôture. Ce n’est ni un retour au cours exact ni une métrique sur des prix bruts.

Sur **1 826 dates** 2017–21 : **600 fermetures (32,86 %)**, après 15,68 h en moyenne dans le jour clos. 438 fermetures TRAIN long, 215 court.

| Variante | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| BOWFLIP, TRAIN long | 54,080 % |
| BOWFLIP, TRAIN court | 53,995 % |
| Même fermeture, durée seule | 54,343 % |
| Intérieur permuté, TRAIN long | 54,470 % |
| Fenêtre fixe, TRAIN long | 53,563 % |

Le long change 87 décisions. Δ contre TWIN −0,441 point, IC mensuel apparié [−1,327 ; +0,506]. Son Brier est légèrement meilleur (0,247626 contre 0,247736), mais le témoin permuté classe mieux et le critère principal ne s’améliore pas. Pas de confirmation ni de sélection. Deux lectures CPU identiques, départage strict non changé, réserve fermée.

[Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/bowflip_d1_859.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/bowflip_d1_859.py out/bowflip`.
