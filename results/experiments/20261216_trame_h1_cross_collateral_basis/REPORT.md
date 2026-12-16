# BTC H+1 : la direction de l’écart de prime n’aide pas

[Protocole](PROTOCOL.md) · [Collecteur](fetch.py) · [Code](run.py) · [Agrégats et SHA-256](metrics.json)

Sur **2 196 heures communes**, le désaccord signé entre les primes COIN-M et USD-M fait **55,688 %** contre **55,355 %** pour CUT. Il perd en décembre 2020 et fait moins bien que le témoin retardé et le témoin non orienté. **L’hypothèse signée ne passe pas le test.**

| Prévision H+1 | Déc. 2020 (744 h) | Mai et sept. 2021 (1 452 h) | Ensemble |
|---|---:|---:|---:|
| CUT | 58,224 % | 54,098 % | 55,355 % |
| Amplitude de l’écart et niveau moyen | 58,977 % | 54,920 % | 56,151 % |
| Ajout de l’écart signé | 57,784 % | 54,695 % | 55,688 % |
| Ajout signé décalé de deux heures | 57,909 % | 54,838 % | 55,817 % |

Le témoin non orienté gagne **+0,796 point** sur l’ensemble (114 corrections, 94 nouvelles erreurs), avec des différences positives sur les deux lots. Son intervalle par semaines est toutefois **[−0,418 ; +1,912] points**. C’est une piste à reproduire telle quelle sur d’autres mois, pas une amélioration confirmée. L’ajout signé corrige 124 erreurs et en introduit 117 ; intervalle **[−0,965 ; +1,466] points**.

Les 24 archives officielles sont vérifiées ; 2 178 origines TRAIN et 2 196 MONITOR sur 2 208 prévues. Le contrôle décalé conserve les variables communes à date et retarde le seul ajout signé. Chaque contrat est rapporté à son propre indice, les bougies sont fermées au plus tard une heure avant l’origine et toutes les décisions utilisent `p > prior`. La clôture d’archive n’est pas une preuve de l’heure de réception. Réserve 2022–2026 fermée.