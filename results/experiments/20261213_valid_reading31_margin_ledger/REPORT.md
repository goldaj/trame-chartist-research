# VALID : le gain de confiance vient de loin du seuil

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Vérifié 43 800 origines appariées, UTC pré-2022, strictement croissantes, dont un saut de 25 h conservé au lieu de fabriquer les 24 points intermédiaires. Le contrôle initial de continuité stricte a rejeté cette série ; le critère correct est la cohorte exacte du protocole, pas son interpolation. Rejeu avec Python, NumPy et les quatre archives épinglées : `OPENBLAS_NUM_THREADS=1 python check.py chemin_du_cache`.

| Bras | Direction % | Décisions inversées | Δ Brier (×10⁻⁶) | Même décision / inversée | Même décision / inversée à marge ≥1 pt |
|---|---:|---:|---:|---:|---:|
| minimax | 55.583 | 395 | -6.392 | -10.217 / 3.824 | -10.538 / 0 |
| equal | 55.714 | 0 | 0.01 | 0.01 / 0 | 0.01 / 0 |
| needle | 55.607 | 440 | -47.103 | -48.681 / 1.578 | -48.745 / 0 |
| rotation | 55.605 | 493 | -51.898 | -54.98 / 3.082 | -52.977 / 0 |
| cross | 55.479 | 827 | -13.545 | -30.96 / 17.415 | -33.467 / 0.493 |
| shift | 55.485 | 846 | -30.497 | -47.403 / 16.906 | -49.071 / 0.309 |

CUT : 55,714 %. Pour les trois mécanismes principaux, **la totalité du mieux en Brier brut est expliquée par le loin du seuil** ; plus près, le cumul stagne ou se détériore, et inverser les décisions augmente le Brier au total. Points tournés (NEEDLE) et interactions retardées (MISALIGN) font mieux en Brier, sans montrer un avantage directionnel. Ce diagnostic est descriptif sur trois candidats de [la lecture 0031](../../../research/plateau_audit/reading/0031.md), pas une règle d’arbitrage ni un motif pour retoucher le seuil sur ces origines. Réserve fermée.