# D1-791 · ETHRELAY

Lorsque deux blocs ont le même sens ETH/USDT, le premier peut être porté par la jambe BTC/USDT et le second par la jambe ETH/BTC. Le relais ferme **45 jours sur 323 appariés (13,9 %)** et change 14 décisions de TWIN. La direction reste **exactement à 57,613 % sur ces 323 jours**, comme TWIN (IC de l’écart [−3,066 ; +3,482] points). Sur la cohorte entière, les deux restent à **54,521 %**.

| Coupe | Émissions TRAIN | Émissions MONITOR | Direction sur 323 jours |
|---|---:|---:|---:|
| BTC/USDT puis ETH/BTC, signe conservé | 36 | 45 | 57,613 % |
| Ordre inverse, signe conservé | 31 | 29 | 56,664 % |
| BTC/USDT puis ETH/BTC, signe libre | 56 | 74 | 56,176 % |
| ETH/BTC retardé d’un jour | 1 | 0 | Non ajusté |
| TWIN | — | — | 57,613 % |

Le Brier nominal du candidat est 0,248785 contre 0,248819. Le bras retardé échoue surtout à satisfaire la concordance avec ETH/USDT direct : ce n’est pas un témoin de qualité prédictive à couverture égale. La décomposition justifie une phrase causale sur des **variations de dernières cotations**. Elle ne permet pas de dire qui a pris l’initiative ni d’inférer un arbitrage. Juillet 2021 reste absent de l’archive ETH/USDT, sans imputation ; TRAIN a 335 jours communs, dont 36 émissions pour le candidat.

[Protocole](PROTOCOL.md) prépublié (`7e02de62fc89445793f9489dd2b70758645f1403`), [code et fixtures](../../../research/token_grammar/ethrelay_d1_791.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`f7e647b370c3a0ce79efc713a9234f7af4ff39a3cfb6d75a332dc0cee109bc6d`) et des sorties privées (`6ba343aebb574e36638441b43913c2b1a4889095dd32bf5a0c69a1038c77dfae`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ethrelay_d1_791 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
