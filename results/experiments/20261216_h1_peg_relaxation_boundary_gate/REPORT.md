# H+1 — Le retour dans la bande USDC/USDT ne dépasse pas le témoin retardé

| Direction équilibrée BTC | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote non filtré | 56,486 % | 53,755 % |
| Retour de ≥5 pb à ≤2 pb | 56,853 % | 53,864 % |
| Retour huit heures auparavant | 56,855 % | 53,875 % |
| Frontière inverse : sortie de la bande | 56,843 % | 53,784 % |

Le retour active le vote sur 157/90 heures, le déphasage sur 159/90. Il répare six cas et en abîme quatre en 2020, puis neuf et quatre en 2021, mais le retard fait légèrement mieux les deux fois. Les écarts appariés vs CUT du candidat, +0,023 [−0,033 ; +0,088] et +0,057 [−0,035 ; +0,196] point, sont incertains. Le Brier est plus mauvais que CUT en 2020 et quasi identique en 2021.

Même parent et trois grammaires que [le menu gelé](../20261216_valid_h1_shape_menu_oracle/REPORT.md), archives pré-2022 de [PEGSTRESS](../20261216_d1_peg_crossing_pressure_gate/REPORT.md). Traces sans cours individuels. Rejeu `PYTHONPATH=. python check.py entrelacs.py chiral.py phase.py parent.py loader.py racine_trame`. Repli CUT à tout trou des quatre observations, âge au moins une heure avec horodatage de clôture. Aucune réserve.
