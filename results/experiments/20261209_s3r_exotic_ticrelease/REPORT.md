# H1-778 · TICRELEASE

Sur les **30 heures d'annonce** exploratoires, la composition privée/officielle passe de **60,0 % à 72,5 %** d'exactitude équilibrée par rapport à CUT. Ce sont **cinq décisions corrigées, aucune dégradée**. Le net seul en corrige trois ; la composition en apporte deux de plus, sans avantage établi contre lui (borne corrigée de l'écart global égale à zéro). Ce test n'atteint pas l'objectif de 60 % sur l'ensemble : 55,725 % contre 55,714 % CUT, soit **+0,011 point** sur 43 800 origines, sans preuve indépendante.

| Variante | Première heure stricte : 30 annonces, 20 hausses | Une heure plus tard : mêmes annonces, 16 hausses | Global, règle à l’heure nominale |
|---|---:|---:|---:|
| CUT | 60,00 % | 37,95 % | 55,714 % |
| Net relatif | 67,50 % | 48,21 % | 55,721 % |
| Net et compensation sans identité | 67,50 % | 45,09 % | 55,721 % |
| Net/100 Md$ borné | 67,50 % | 45,09 % | 55,721 % |
| Composition complète | 72,50 % | 45,09 % | 55,725 % |

Première heure : gain contre CUT de +12,50 points, IC trimestriel exploratoire [ +2,78 ; +22,92 ], 12 blocs observés. Décalage : +7,14 points, IC [0 ; +15,38], et la composition ne bat plus le net relatif. Le **Brier de la composition est inférieur à CUT mais moins bon que les trois témoins** sur la première heure (0,222292 vs 0,222577 pour CUT, net relatif 0,221607). Le test cible l'heure suivant une **horloge nominale**, pas la réception vécue. Sa conclusion pratique est de qualifier d'autres annonces et de vérifier si cette poignée de corrections se reproduit, pas de promouvoir le modèle.

Ajustement scellé uniquement sur 22 éditions pré-2017. Le [corpus épinglé](corpus.json) ne contient que les premières éditions et conserve leurs sources. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ticrelease_h1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU, 1,51 puis 1,44 s, mêmes agrégats, coefficients et sorties privées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.ticrelease_h1 exotic778/a`, puis `b`. Réserve fermée.
