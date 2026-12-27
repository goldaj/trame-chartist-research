# H+1 · Information des signes pairs, oracle conditionnel

21 rejeux de parité du lot BTC/LTC/ETH déjà ajusté, BA et métriques appariées vs LAST identiques, 1452 TRAIN / 1448 TEST (717 et 731). 18 diagnostics et 7200 placebos (par mois de TEST et dernier signe). 12 SHA Bitstamp confirmés, pas de téléchargement, réserve fermée, fixtures et borne information PASS. Pas de nouveau fit ni choix de modèle.

| Cible | Bras | I (nats) | p95 permutation | p95 rotation | BA oracle fine | Δ oracle pp |
|---|---|---:|---:|---:|---:|---:|
| BTC | P1 | 0.000827 | 0.002483 | 0.002191 | 57.261 % | 0.000 |
| BTC | P2 | 0.002212 | 0.001843 | 0.001749 | 57.261 % | -0.000 |
| BTC | BOTH | 0.002903 | 0.004126 | 0.004016 | 57.261 % | -0.000 |
| BTC | COUNT | 0.002414 | 0.003445 | 0.003185 | 57.261 % | 0.000 |
| BTC | LAG | 0.000664 | 0.003698 | 0.003483 | 57.261 % | 0.000 |
| BTC | DISCORD | 0.001244 | 0.002117 | 0.001984 | 57.261 % | 0.000 |
| LTC | P1 | 0.000940 | 0.002009 | 0.002132 | 53.971 % | 0.426 |
| LTC | P2 | 0.000345 | 0.001931 | 0.002191 | 53.545 % | 0.000 |
| LTC | BOTH | 0.002887 | 0.004454 | 0.004710 | 54.251 % | 0.705 |
| LTC | COUNT | 0.002416 | 0.003092 | 0.003897 | 54.251 % | 0.705 |
| LTC | LAG | 0.002444 | 0.003551 | 0.003987 | 53.901 % | 0.356 |
| LTC | DISCORD | 0.001335 | 0.001890 | 0.002100 | 53.545 % | -0.000 |
| ETH | P1 | 0.000366 | 0.002161 | 0.001955 | 55.261 % | 0.000 |
| ETH | P2 | 0.000003 | 0.002004 | 0.001942 | 55.261 % | 0.000 |
| ETH | BOTH | 0.000455 | 0.004090 | 0.004604 | 55.261 % | 0.000 |
| ETH | COUNT | 0.000248 | 0.002948 | 0.003808 | 55.261 % | 0.000 |
| ETH | LAG | 0.000700 | 0.002953 | 0.003260 | 55.261 % | 0.000 |
| ETH | DISCORD | 0.000039 | 0.002050 | 0.002113 | 55.261 % | 0.000 |

**BTC** : I du pair ETH (P2) = 0,002212 nat, dépasse les deux p95, pourtant zéro gain oracle BA : tous les six raffinements reproduisent le plafond empirique du dernier signe **57,261 %** (aux erreurs d'arrondi près). COUNT H+1 I 0,002414 nat sous p95 0,003445/0,003185, oracle 57,261 %, modèle causal déjà mesuré 55,883 %. Cela distingue le cas J+1 où COUNT a présenté 59,011 % exploratoires : aucune preuve de transport à l'échelle H+1, où le nombre de pairs est différent (deux, pas trois). ETH aucun raffinement n'augmente le plafond 55,261 % ; LTC oracle max BOTH/COUNT 54,251 % vs coarse 53,545 %, mais I sous placebo.

Seul 1/18 I empirique dépasse les deux p95. Même cette information additionnelle ne suffit pas à traverser la frontière BA. Les rotations conservent l'ordre cyclique par groupe (mois, signe), pas la dépendance temporelle arbitraire. Aucun test multiple corrigé, pas de score indépendant, aucune promotion. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
