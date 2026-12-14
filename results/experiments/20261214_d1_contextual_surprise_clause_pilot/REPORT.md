# J+1 — la surprise contextuelle émet douze fois sans gain

Sur **358 origines** appariées en 2021, l'automate ferme douze tokens (3,35 %), dont onze directionnels et un neutre. Le premier déclenchement survient 1 fois au septième pas, 4 fois au huitième, 7 fois au neuvième. Le masque retardé d’un jour contient autant de dates, mais **aucune en commun** et cinq erreurs TWIN au lieu de trois.

| Bras | BA locale | BA globale avec repli | Réparations / dégâts |
|---|---:|---:|---:|
| TWIN | 55,931 % | 54,521 % | — |
| Signe du déclencheur | 55,919 % | 54,512 % | 2 / 2 |
| Dernier signe 2 h, même masque | 56,192 % | 54,563 % | 3 / 2 |
| Net 18 h, même masque | 55,087 % | 54,351 % | 2 / 5 |
| Mot 24 h en retard, propre masque | 55,087 % | 54,351 % | 3 / 6 |

Même avec trois corrections parfaites, le masque contemporain atteint au plus **54,682 %** sur les 1 826 jours globaux. Les intervalles par mois contiennent zéro ; avec 12 activations, pas de conclusion positive forte pour le dernier signe. Cette rareté est comparable à celle du pilote [H+1](../20261214_h1_contextual_surprise_clause_pilot/REPORT.md), sans en faire une validation commune. Détecter un mot rare ne suffit pas à corriger ce jour-là.

Neuf variations issues de clôtures Binance de 2 h sur heures contiguës, fenêtre terminée à t−1h, empreinte de la référence et assertions UTC dans le [code](contextual_surprise_d1.py). Précontrôle D1 et fixtures causales réussis. Pas d’ajustement, aucune réserve. Rejeu : `python contextual_surprise_d1.py daily39/private_predictions.npz crossvenue02`.
