# D1 — Pondérer le centre par le volume n’améliore pas la direction

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Déplacement seul | **57,765 %** | 51,751 % |
| Excursions autour du centre pondéré | 56,409 % | 53,423 % |
| Excursions autour du centre sans volume | 55,592 % | 55,535 % |
| Pondération tournée de huit heures | 55,698 % | 52,862 % |

Le volume modifie le code sur **98/70 jours** face à la pondération tournée. Le bras principal répare/dégrade **35/40** décisions en 2020 et **21/29** en 2021. Son Brier s’améliore en 2020 (0,241452 vs 0,243257 pour TWIN), mais se dégrade en 2021 (0,252616 vs 0,249911). Le signe du déplacement et ses excursions restent distincts : l’ajout de la pondération ne bat pas le centre simple en 2021.

Le repère est une moyenne pondérée des log-clôtures horaires, pas un prix moyen réellement traité. Il ne peut être émis qu’après la clôture du bloc complet. Contrôle UTC et invariance d’unité passés. 366 et 365 mêmes jours, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
