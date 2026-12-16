# D1 — Le délai de retour à l'ouverture ne fait pas mieux que TWIN

| Bras | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | **56,652 %** | **55,698 %** |
| Premier départ, sans délai | 55,592 % | 52,032 % |
| Délai de retour après départ | 53,677 % | 53,877 % |
| Chemin tourné de huit heures | 53,183 % | 52,073 % |

Le départ est mesuré contre le quart de l’amplitude logarithmique de la veille. Le délai fait légèrement mieux que la rotation mais moins bien que la version sans délai en 2020, et reste en retrait de TWIN dans les deux lots. Il corrige 31 et 37 erreurs, mais en crée 45 et 43. Le score Brier de 2020 baisse à 0,242787 (TWIN 0,243257), moins que le témoin tourné (0,241810); en 2021 il se dégrade (0,252882 contre 0,249911). Le sens final et le rendement total du jour sont les mêmes pour tous les bras, pas la trajectoire.

Le retour se décide au franchissement sur clôtures horaires, pas avec les mèches; le manque de départ ou de retour est codé distinctement selon le sens de départ. Précontrôle UTC et fixtures passés, 1 075 jours TRAIN, réserve fermée. `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
