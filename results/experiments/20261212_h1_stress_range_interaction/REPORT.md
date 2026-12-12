# H+1 : croiser le stress externe et l’amplitude BTC ne relève pas CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Préfixe Cboe](../20261212_world_spx_gold_wti_iv_breadth/REPORT.md). Même 14 036 origines appariées, **9 288** en ajustement. Une amplitude haute, définie sans labels par le quartile de l'ajustement, dépasse **1,363×** la médiane des 24 dernières heures précédentes. Aucune valeur future utilisée dans ce ratio. OVX lié à USO/WTI, pas Brent.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | 55,947 % | **0,245097** | – |
| Amplitude BTC seule | 55,588 % | 0,245199 | 430 / 464 |
| BTC + majorité, additif | 55,749 % | 0,245188 | 509 / 524 |
| Interaction fraîche | **55,784 %** | 0,245209 | 491 / 500 |
| Interaction retardée | 56,004 % | 0,245165 | 456 / 431 |

L'interaction fraîche donne **+0,035 point** contre le modèle additif, IC mensuel **[−0,195 ; +0,251]** ; elle perd face à CUT. Le témoin retardé devant CUT est lui aussi dans l'intervalle compatible avec zéro **[−0,267 ; +0,399]** et n'est pas proposé comme résultat. Pas d'ajustement après score ni accès à la réserve. Prévisions par cas gardées locales.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_stress_range_interaction/check.py results/experiments/20261212_h1_spx_gold_wti_iv_breadth/check.py PRÉFIXE_CBOE`.