# D1-862 · PERSPECTRUM : la diversité des ordres n’améliore pas J+1

Les six ordres ternaires sont recherchés comme sous-séquences de dix corps H2. La lettre provient du ratio clôture / ouverture. Sur **1 826 dates** 2017–21, **374** fenêtres ferment (20,48 %), en moyenne après **18,08 h** dans la fenêtre ; 268 émissions en TRAIN long, 147 en court. La double couverture donne 603 fermetures, et le témoin par comptes 757.

| Variante | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| PERSPECTRUM, TRAIN long | 54,343 % |
| PERSPECTRUM, TRAIN court | 54,673 % |
| Même fermeture, durée seule | 54,453 % |
| Deux couvertures successives, TRAIN long | 54,241 % |
| Deux occurrences de chaque classe, TRAIN long | 53,936 % |
| Fenêtre de 20 h, TRAIN long | 54,461 % |

Le long change 21 décisions. Δ contre TWIN −0,178 point, IC mensuel apparié [−0,654 ; +0,302] ; Brier 0,247760 contre 0,247736. Le court est légèrement au-dessus du repère sur ce lot, sans confirmation et sans amélioration du Brier. L’horloge ne fournit pas de gain établi.

Vérification : 1 024 fenêtres synthétiques contre le parseur glouton, deux lectures CPU identiques. [Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/perspectrum_d1_862.py) · [Agrégats](metrics.json). Réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/perspectrum_d1_862.py out/perspectrum`.
