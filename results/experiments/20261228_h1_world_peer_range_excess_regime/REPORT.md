# H+1 · transport des régimes d'amplitude des pairs

**Le transfert ne valide pas l'effet directionnel.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/6b2fa923fb43352b231c981c4e66c21874722503/results/experiments/20261228_h1_world_peer_range_excess_regime/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 36 évaluations, 12 SHA, 15 fixtures. Deux exécutions identiques SHA256 343db1acdc0d286e8282fe756bf2bcff740651945725f3b6beb24aec8a94a733. 1 429 TRAIN août/septembre 2019, 1 429 DEV novembre/décembre 2019, octobre exclu causalement. Aucun nouvel accès réseau ou réserve.

| Bras | BTC BA | LTC BA | ETH BA | BTC Δ net vs COUNT | BTC borne vs COUNT pp |
|---|---:|---:|---:|---:|---:|
| LAST | 56,902 | 53,355 | 55,160 | 19 | 0,598 |
| COUNT | 55,510 | 53,355 | 54,392 | 0 | 0,000 |
| PEER-RANGE | 54,516 | 52,235 | 54,888 | -17 | -2,369 |
| PEER-ABS | 54,151 | 53,265 | 54,392 | -19 | -2,325 |
| PEER-EXCESS | 55,599 | 52,582 | 53,964 | -2 | -1,496 |
| LAG-RANGE | 54,056 | 51,613 | 55,082 | -22 | -2,673 |
| LAG-EXCESS | 54,461 | 50,517 | 54,851 | -17 | -2,331 |
| OWN-RANGE | 56,163 | 51,611 | 54,883 | 9 | 0,098 |
| OWN-ABS | 55,300 | 54,984 | 54,593 | -5 | -1,773 |
| JOINT-RANGE | 53,473 | 53,611 | 55,630 | -32 | -3,713 |
| JOINT-EXCESS | 53,242 | 53,768 | 53,578 | -33 | -4,508 |
| JOINT-LAG-EXCESS | 54,431 | 51,119 | 55,973 | -17 | -3,361 |

BTC: R et A diffèrent sur 646/1 429 contextes, X et A sur 926, R retardé sur 790, X retardé sur 856. PEER-EXCESS donne 55,599 % contre COUNT 55,510 %, mais −2 réponses nettes et borne -1,496 pp. OWN-RANGE améliore localement COUNT de +9 réponses et borne +0,098 pp, mais demeure sous LAST (56,902 %) avec borne négative. ETH JOINT-RANGE 55,630 % vs COUNT 54,392 %, +18 réponses, borne +0,265 pp, mais témoin JOINT-LAG-EXCESS 55,973 % et borne négative vs LAST. LTC OWN-ABS +34 réponses vs COUNT mais borne -0,276 pp. Aucune validation indépendante, pas de 60 % ni de promotion. Le phénomène local ETH J+1 2019 n'est pas transporté de manière convaincante à H+1.
