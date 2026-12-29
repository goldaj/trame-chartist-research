# Calibration équilibrée du routeur d'erreurs J+1

[Protocole](PROTOCOL.md) enregistré avant calcul (`fb92f84573a67a54352d995b324999dac9f6c41e`). 1 024 fixtures de codes et 16 200 combinaisons de comptes vérifient par comparaison entière l'identité entre décision directe et correction selon la classe proposée, égalités conservant la prévision. 42/42 bras-fenêtres historiques reproduisent exactement la BA et les nombres de bascules/réparations/dommages ainsi que leurs bornes ; deux replays identiques. 30 nouvelles évaluations, soit 72 au total. Même support, mêmes horloges, même décodeur gelé et année de calibration distincte.

| Bras équilibré | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne Δ vs non pondéré 2020/21 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| STATIC-BAL | 55.274 | 54.954 | 49.180 | 48.653 | 50.239 | 52.992 | 0.097 |
| ERR1-BAL | 55.274 | 54.954 | 49.180 | 46.324 | 50.822 | 49.294 | 0.000 |
| ERR8-BAL | 52.613 | 54.057 | 49.807 | 49.766 | 50.890 | 48.500 | -0.259 |
| STREAK-BAL | 53.811 | 54.799 | 49.902 | 48.031 | 52.651 | 51.400 | -1.110 |
| DELAY-BAL | 52.518 | 54.634 | 48.442 | 48.901 | 49.327 | 47.740 | 0.000 |

BA en %. 2015 STATIC-BAL remplace la constante 50 % par 55,274 %, borne contre STATIC +1,335 pp ; aucune nouvelle décision face au décodeur COUNT8. STREAK-BAL améliore son homologue faible en 2015 (borne +0,324), mais perd vs COUNT8. En 2018 STATIC-BAL inverse exactement les 365 décisions COUNT8 (177R/188H), 48,653 % vs51,347 %, borne −8,302 pp. L'alignement d'objectif ne garantit pas la stabilité temporelle de l'orientation.

2020–21 STATIC-BAL revient à COUNT8 52,992 % au lieu de 50 %, 424 décisions changées vs STATIC, borne +0,097 pp. Les autres bras ne transportent aucune amélioration : ERR1-BAL et DELAY-BAL reproduisent leurs versions non pondérées, ERR8-BAL 48,500 % modifie deux décisions, STREAK-BAL 51,400 % en modifie 26. Aucun des cinq bras équilibrés n'a une borne strictement positive vs COUNT8 ou STATIC-BAL dans les six fenêtres. LAST57,362 reste supérieur en 2020–21. Correction de la fonction d'objectif utile pour éviter le faux gain dû à constante, pas nouvelle source d'avantage. Réserve fermée ; pas de promotion.

[Code](runner.js) · [Métriques](METRICS.json).
