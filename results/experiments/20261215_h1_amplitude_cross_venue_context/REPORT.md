# H+1 — Le mélange Bitstamp et Binance apporte un petit gain d’amplitude, pas un signal de sens

| Brier ordonné marginal (plus bas = mieux) | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| Fréquence simple 90 j | 0,18639 | 0,19693 |
| Contexte Bitstamp BTC/USD | 0,18287 | 0,19682 |
| Contexte Binance BTC/USDT | 0,18277 | **0,19660** |
| Contexte Binance retardé de 24 h | 0,18310 | 0,19661 |
| Moyenne fixe des deux modèles | **0,18270** | 0,19663 |

Le mélange bat légèrement Bitstamp seul sur les deux lots : gain absolu **0,000163** [+0,000035 ; +0,000321] et **0,000185** [+0,000080 ; +0,000281], soit moins de **0,10 %** de perte en moins. Le mélange n’est pas supérieur à Binance seul au deuxième semestre. Binance seul améliore la fréquence simple d’environ **1,94 %** puis **0,17 %**, mais l’incertitude du deuxième semestre croise zéro. Il ne bat pas de façon convaincante sa propre version retardée. Les états des deux places sont identiques dans **7 593/8 678** fenêtres communes (~87,5 %).

La cible reste l’amplitude Bitstamp et CUT pour le sens n’est jamais modifié ; aucune donnée 2022–26, aucun score directionnel ajouté. Ces archives concernent BTC/USD et BTC/USDT à la même époque, pas deux validations indépendantes. La petite différence mérite un contrôle, pas une déclaration de percée. Troncature vérifiée, gardes appliquées, cibles conservées et repli fréquence lors d’une absence. Rejeu sous verrou H1 et un fil : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
