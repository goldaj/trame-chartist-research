# H+1 · DVOL n’améliore pas de façon robuste le prochain quartile d’amplitude

Ajustement sur **2 086 heures** d’avril–juin 2021 ; mesure sur **1 367 heures** d’octobre–novembre. Les quartiles d’amplitude normalisée sont figés avant le test. La direction reste intégralement celle de CUT (**56,29 %** sur ce lot).

| Modèle réappris après chaque clôture | Quartile exact | Brier ordinale ↓ | Log-loss ↓ |
|---|---:|---:|---:|
| Fréquence générale | 25,82 % | 0,211946 | 1,386260 |
| Volatilité réalisée seule | 26,77 % | 0,212105 | 1,386740 |
| Variation de DVOL seule | 24,58 % | **0,211675** | 1,386464 |
| Fusion spot + DVOL | 27,07 % | 0,212080 | 1,389106 |
| Fusion avec DVOL plus vieille d’un jour | **28,24 %** | 0,212233 | 1,387347 |

Ajouter DVOL à l’état spot change 535 modes ; quatre token exacts supplémentaires seulement par rapport au spot. L’écart de Brier ordinale de la fusion contre spot est de **−0,000025**, intervalle hebdomadaire apparié **[−0,000530 ; +0,000441]**. Le témoin plus ancien fait mieux en exactitude et log-loss. Le mélange figé a une exactitude légèrement supérieure au même mélange réappris (27,58 % vs 27,07 %) et une Brier moins bonne (0,212788 vs 0,212080). Il faut donc distinguer ce que la boucle améliore dans la distribution de ce qu’elle fait au token le plus probable.

Les pauses du fichier source ne sont pas imputées. Délai reconstruit, réception historique non observée ; mutation des labels de test passée, aucune réserve. Ce résultat n’annule pas [l’amélioration observée avec le ratio spot](../20261216_h1_token_threshold_scores/REPORT.md), sur d’autres lots/bras. Il ne valide pas DVOL comme source additionnelle pour ce token.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py panel_dvol.json`.
