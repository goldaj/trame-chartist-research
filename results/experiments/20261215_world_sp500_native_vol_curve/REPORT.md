# WORLD · La pente du VIX ne prédit pas mieux le S&P 500 sur les deux lots

Test de la direction propre du [S&P 500 indice de prix](https://fred.stlouisfed.org/series/SP500) de clôture à clôture, avec [VIX](https://fred.stlouisfed.org/series/VIXCLS) et [VIX à trois mois](https://fred.stlouisfed.org/series/VXVCLS) strictement datés avant l’origine. Aucun signal du jour de départ ni ouverture de la réserve. Les données ne sont pas un ETF ou un contrat du bot; la marge d'un jour n'atteste pas leur première réception.

| Bras, précision équilibrée | 2020, 253 séances | 2021, 251 séances |
|---|---:|---:|
| S&P 500 seul | 45,21 % | 54,93 % |
| + niveaux VIX et VIX3M | 43,69 % | 50,74 % |
| + pente VIX/VIX3M et son interaction | 50,03 % | 50,21 % |
| + pente retardée de cinq observations | 50,80 % | 49,34 % |

La pente gagne **4,82 points** face au modèle simple de 2020 (IC mensuel [+0,75 ; +8,58]), mais ce modèle simple était à 45,21 % et le témoin retardé monte davantage. En 2021, l’écart s’inverse : **−4,71 points**, 42 réparations et 49 dommages. Le Brier de la pente se dégrade les deux années par rapport au prix seul. La relation ne passe pas le test de transfert; pas de choix d’un autre décalage après examen du lot.

742 cas TRAIN 2017–19, 1 259 clôtures SP500 dans l’archive; aucune clôture fictive pendant les jours fériés. [Protocole](PROTOCOL.md) fixé au commit `573dab746eca8e8825349a9d6d7f1b535b082716`. Rejeu `python check.py <archive-SP500> <archive-VIX> <archive-VIX3M>`; [scores](metrics.json), [code et empreintes](check.py). Cours sous droits non redistribués.