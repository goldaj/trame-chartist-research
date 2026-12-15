# WORLD : les grands mouvements aident ponctuellement Nasdaq, pas assez pour valider un gain

Cible **Nasdaq Composite à la prochaine séance**, distincte de BTC. 4 530 clôtures au prix positif après retrait des lignes à zéro. 3 997 et 4 250 séances TRAIN, embargo de vingt séances ; rang de l'amplitude calculé seulement sur les réponses TRAIN et dans chaque signe. Toutes les branches partagent les mêmes entrées et le même classifieur logistique. Ce n'est pas le correcteur ridge résiduel de BTC : on ne peut pas attribuer aux actifs seuls une différence de scores entre ces deux pilotes.

| BA | 2020 (253) | 2021 (252) |
|---|---:|---:|
| Poids uniformes | 59,126 % | 51,342 % |
| Accent sur gros mouvements | **61,528 %** | 52,243 % |
| Accent sur petits mouvements | 55,829 % | 48,093 % |
| Témoin mois×signe | 55,596 % | 48,543 % |

Le point **61,528 %** est spécifique à l'année 2020 et à un autre actif. Face à l'uniforme, +2,402 et +0,901 points, intervalles appariés par mois [−2,089 ; +7,106] et [−1,217 ; +3,403]. Le ratio de réparations/dégradations est 19/14 puis 8/6. Brier baisse aussi légèrement (0,24684 et 0,24949 contre 0,24780 et 0,24964), mais aucune preuve de gain au-dessus du simple. Ne pas traiter ce point comme le seuil TRAME BTC. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <archive-Nasdaq-pré2022>`.