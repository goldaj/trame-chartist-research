# VALID — 85 % du petit gain Brier à J+1 vient de décisions inchangées

[Protocole](PROTOCOL.md) e089878. Rejeu du [pilote scission Arca](../20261212_d1_paxg_arca_duration_split/REPORT.md), 347 jours, poids et seuil inchangés. Un Brier plus bas est meilleur. Contrastes exprimés en unités de Brier, pas en points de précision équilibrée.

| Scission moins | Différence Brier | IC95 par mois | Contribution directions stables | Contribution directions différentes |
|---|---:|---|---:|---:|
| TWIN | −0,000614 | [−0,002771 ; +0,001746] | −0,000525 (284 jours) | −0,000090 (63 jours) |
| Retard 7 j | −0,000275 | [−0,001079 ; +0,000491] | −0,000204 (332 jours) | −0,000071 (15 jours) |

Face à TWIN, **85,4 %** du déplacement total du Brier provient de probabilités ajustées sans changer de direction. Sur les cas basculés, le petit déplacement favorable du Brier coexiste avec **31 décisions réparées et 32 dégradées** : les critères n'évaluent pas la même chose. L'amélioration probabiliste n'est pas établie face à TWIN ou au retard ; aucune promotion. Rejouer `overlap.py` depuis racine des archives, avec le `check.py` du pilote dans le dossier voisin. Pas de cas individuels, pas de réserve.
