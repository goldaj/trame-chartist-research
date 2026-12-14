# H+1 : la taille moyenne des transactions ne donne pas un meilleur signal stable

| TRAIN → lot | Cas | CUT | Taille moyenne | Nombre | Volume | Taille moyenne décalée |
|---|---:|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 56,781 % | 56,793 % | 56,831 % | 56,842 % |
| 2017–19 → 2021 | 8 759 | 53,813 % | 53,867 % | 53,572 % | 53,744 % | 53,686 % |
| 2020 → 2021 | 8 759 | 53,813 % | 53,417 % | 53,757 % | 53,733 % | 53,836 % |

La taille moyenne aide légèrement en 2021 avec le TRAIN long (63 réparations / 58 dégâts, Brier 0,248124 vs 0,248218). La borne appariée de −0,114 point ne confirme pas le gain. L'entraînement récent inverse le résultat (46/81) et le témoin décalé bat ce bras. La moyenne volume/nombre ne révèle ni la distribution ni le sens des exécutions. Signal écarté ; contrôle mensuel seed 42, pas de réserve. Rejouer `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`.