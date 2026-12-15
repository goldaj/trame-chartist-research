# BTC H+1 : lire ETH/BTC sur la durée du dernier mouvement n’améliore pas CUT

La longueur du dernier mouvement dans un même sens est **une heure en médiane** sur les deux lots. La grammaire compare le rendement ETH/BTC pendant ce mouvement à celui d'un bloc antérieur de même durée, jusqu'à douze heures par bloc. Elle perd sur les deux années explorées.

| BA BTC/USD prochaine heure | 2020 S2 (4 416 h) | 2021 (8 760 h) |
|---|---:|---:|
| CUT local | 57,460 % | 53,807 % |
| Longueur variable et ETH/BTC aligné | 56,712 % | 53,596 % |
| Longueur fixe quatre heures | 56,786 % | 53,658 % |
| Longueur variable, ETH/BTC retardé de six heures | 56,684 % | 53,653 % |
| BTC/USD seul à longueur variable | 56,911 % | 53,494 % |

La grammaire principale répare **67 puis 103** directions et dégrade **101 puis 121**. Son IC apparié mensuel contre CUT est [−1,058 ; −0,369], puis [−0,587 ; +0,197] point. Ni le Brier légèrement meilleur ni le changement de longueur ne font de ce découpage un signal de direction. Les 4 318/8 533 origines actives ont le même support dans tous les bras ; les autres restent au score avec CUT. Empreintes, coupures exactes et test synthétique contrôlés, sept fermetures historiquement non horaires rejetées avant jointure. Aucun accès à la réserve ni publication unitaire. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
