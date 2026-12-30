# Transport H+1 de la partition inter/intra des marques OHLC

[Protocole préalable](PROTOCOL.md), commit 5a8fb173a7c985ffa7d1eaedb69fa5a28bc8c998. **Négatif : 14/20 bras-fenêtres reproduisent LAST exactement, aucun ne possède de borne positive vs LAST ou COUNT8.** Pas de transfert du résultat isolé J1 à gap7. Sept heures ne sont pas sept jours.

Contrôles : 16 SHA-256, 400 fixtures dont 146 distinctions TIME/CROSS, 364 préfixes, 4/4 BA des témoins parents exactes, deux replays identiques 2,304 s et 2,345 s, SHA256 de a.json afc007b152e79dd8e5ffa1f9414ae1a63f76ea6a35a3891d25d32c197259a7dc. TRAIN 4 215, CAL 4 416, deux fenêtres 1 335. Les quatre marques OHLC ne sont pas quatre échantillons indépendants ; les partitions artificielles ne sont pas des bougies réelles. REV alias exact. 

| Fenêtre | Bras | BA % | Borne absolue % | b vs LAST pt | b vs COUNT8 pt | Plafond dual % | Appui dual |
|---|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — | — |
| 2019AugSep | TIME | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019AugSep | BODY | 54,696 | 52,561 | -0,681 | -1,104 | 54,954 | 1335 |
| 2019AugSep | EXTREMES | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019AugSep | CROSS | 54,862 | 52,817 | -0,700 | -1,166 | 54,954 | 1335 |
| 2019AugSep | OC-HL | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019AugSep | SWAP | 54,967 | 52,808 | -0,510 | -0,879 | 54,967 | 1335 |
| 2019AugSep | TIME-LAG1 | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019AugSep | TIME-LAG7 | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019AugSep | TIME-GAP7 | 54,954 | 52,848 | 0,000 | -0,632 | 55,136 | 1335 |
| 2019AugSep | TIME-REV | 54,954 | 52,848 | 0,000 | -0,632 | 54,954 | 1335 |
| 2019NovDec | LAST | 57,019 | — | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — | — |
| 2019NovDec | TIME | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1333 |
| 2019NovDec | BODY | 57,266 | 55,100 | -0,266 | -0,290 | 57,628 | 1335 |
| 2019NovDec | EXTREMES | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1335 |
| 2019NovDec | CROSS | 57,083 | 54,799 | -0,250 | -0,306 | 57,083 | 1335 |
| 2019NovDec | OC-HL | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1333 |
| 2019NovDec | SWAP | 56,832 | 54,490 | -0,780 | -0,784 | 57,065 | 1335 |
| 2019NovDec | TIME-LAG1 | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1333 |
| 2019NovDec | TIME-LAG7 | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1333 |
| 2019NovDec | TIME-GAP7 | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1335 |
| 2019NovDec | TIME-REV | 57,019 | 54,691 | 0,000 | -0,157 | 57,019 | 1333 |

TIME et TIME-GAP7 donnent exactement LAST 54,954/57,019 %, malgré 957/925 codes différents pour GAP7. OC-HL 246/228 codes différents et aucune bascule. BODY donne 54,696/57,266, 4R8D puis 10R7D, réparations uniquement classe1 et dégâts classe0. Bornes −0,681/−0,266 LAST et −1,104/−0,290 COUNT8. CROSS 54,862/57,083, 13R13D puis5R4D, toutes réparations classe0, dégâts classe1, b−0,700/−0,250 LAST. SWAP ne se distingue pas robustement. Meilleurs plafonds soutenus 55,136 GAP7 et 57,628 BODY. Aucun score nominal ≥60 %. Les différences de codes ne constituent pas une différence directionnelle exploitable. Ne pas retuner.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py <roots 2018H1 2018Q3 2018Q4 2019>` ; [résultats agrégés](results.json). Références locales appariées, pas de vecteurs CUT exacts, aucune réserve ou rentabilité déduite.
