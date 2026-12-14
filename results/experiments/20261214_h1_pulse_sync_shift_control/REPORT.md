# H+1 : synchronie des retournements face aux pulses décalés

8530 heures WARM et 8574/8759 heures MONITOR communes. Même correction de CUT, mêmes pulses élémentaires ; le placebo fait tourner les pulses ETH à l'intérieur des 24 heures déjà connues, sans horaire futur. La fréquence élémentaire des pulses de chaque côté reste identique entre les bras sur l'entrée commune. Tendances au même pas horaire, jamais preuves de priorité intrahoraire.

| Bras | Précision équilibrée | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| separate | 53.639 % | 241 / 256 | 0.24808 | -0.60 |
| synchronous | 53.903 % | 258 / 250 | 0.24802 | -0.42 |
| shift12 | 53.751 % | 253 / 258 | 0.24813 | -0.44 |
| shift3 | 53.728 % | 265 / 272 | 0.24827 | -0.52 |

Les écarts sont exploratoires et concernent la prédiction du signe, non la sociologie d'une synchronisation de marché. Aucun réajustement 2021 ou ordre. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
