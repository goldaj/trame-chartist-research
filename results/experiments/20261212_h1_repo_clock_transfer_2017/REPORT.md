# Le petit effet horaire ne se transfère pas uniformément

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu figé du même ajustement horaire sur 3 467 heures TRAIN 2018–19. `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <archive de l'audit VALID>`. Archives reconstituées et SHA identiques. Aucun taux n'entre dans ce modèle.

| Lot | Heures | CUT | Horloge | Écart | Décisions modifiées |
|---|---:|---:|---:|---:|---:|
| Fenêtres repo 2020–21 | 3 989 | 54,664 % | 55,307 % | +0,643 pt | 6,64 % |
| Mêmes heures ouvrées civiles de 2017, avant publication des indices | 2 080 | 54,588 % | 54,472 % | −0,115 pt | 6,01 % |
| Mêmes heures les week-ends 2020–21 | 1 656 | 54,423 % | 54,672 % | +0,250 pt | 6,58 % |

Brier CUT → horloge : 0,24597 → 0,24528 dans les fenêtres repo, 0,24862 → 0,24965 en 2017, et 0,24802 → 0,24783 le week-end. En 2017, 58 corrections et 67 nouvelles erreurs ; le week-end, 56 et 53. Le petit avantage ne se reproduit pas en 2017 et peut aussi apparaître sans annonce le week-end, hors domaine de jours appris. Ces écarts ne sont pas un test causal de l'effet des annonces, ni une validation indépendante favorable. Ne pas promouvoir. Aucun accès à la réserve 2022–26.
