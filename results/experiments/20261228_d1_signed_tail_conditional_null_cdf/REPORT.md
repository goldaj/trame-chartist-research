# Contrastes de queues normalisés par le nul conditionnel — J+1

**Verdict : normalisation non transportée.** 60 évaluations, 4096 fixtures, 10125 compositions sur153 histogrammes, JS 8546 ms. [Protocole](PROTOCOL.md) gelé dans `dd22a6ba6d8877b79801edab99a17ac19d27af80`, [code](run.js), [agrégats](metrics.json). Quatre témoins LAST/BAG/TAIL-RAW/REST-RAW reproduits à l'identique sur six fenêtres.

| DEV | LAST | TAIL-RAW | TAIL-CDF | REST-RAW | REST-CDF | JOINT | CDF≠RAW TAIL/REST |
|---|---:|---:|---:|---:|---:|---:|---|
| 2015 | 44.059 | 48.475 | 52.282 | 48.215 | 46.933 | 48.212 | 3/66 |
| 2016 | 53.068 | 51.364 | 51.364 | 49.634 | 46.886 | 48.214 | 0/77 |
| 2017 | 46.597 | 52.511 | 52.511 | 50.442 | 51.912 | 55.401 | 0/62 |
| 2018 | 44.368 | 55.331 | 55.331 | 51.816 | 51.778 | 47.611 | 0/63 |
| 2019 | 51.005 | 52.867 | 52.867 | 52.855 | 51.438 | 52.784 | 0/86 |
| 2020–21 | 57.362 | 51.475 | 51.475 | 53.503 | 52.177 | 53.286 | 0/147 |

BA en %, support identique. Le percentile médian du nul est déterministe, ni uniforme en présence d'atomes, ni mesure de probabilité de prévision. TAIL-CDF ne change que trois symboles sur les six DEV (2015); après 2015, les directions sont identiques au TAIL-RAW. En 2015, pourtant l'effet d'ajustement mène à52,282 vs48,475 % ; les trois changements TEST seuls ne suffisent pas à expliquer la différence, les cellules TRAIN peuvent changer. Pas de généralisation en 2020/21 (51,475 %). REST-CDF change 147/731 symboles sur le dernier lot mais fait52,177 vs REST-RAW53,503 et LAST57,362, −36 correctes nettes contre LAST. JOINT53,286, −18 nettes. ROT/REVERSE/LAG changent 499/468/150 tokens JOINT et ne dépassent pas LAST. Le nul synthétique conditionné aux signes décrit une transformation; n'établit pas l'indépendance réelle des signes et modules. Aucune promotion, TWIN non apparié, réserve fermée.
