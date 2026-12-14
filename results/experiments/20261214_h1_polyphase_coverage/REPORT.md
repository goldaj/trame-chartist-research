# H+1 : la rencontre 3:2 est trop étroite pour porter seule un changement

Union des deux polarités, mêmes heures UTC, garde d'une heure. Les parenthèses sont des **plafonds après coup en % équilibrés**, non des résultats prévisionnels. La colonne CUT est le score de référence sans correction.

| Lot | Heures | CUT (%) | Ratio sans phase | Ratio et phase compatible | Rencontre observée | Pulses simultanés sans ratio |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 8760 | 56.819 | 42 (57.024 %) | 42 (57.024 %) | 4 (56.841 %) | 3482 (74.301 %) |
| 2021 | 8759 | 53.813 | 30 (53.951 %) | 30 (53.951 %) | 8 (53.836 %) | 3172 (70.935 %) |

Les horloges sont réinitialisées sur trous ; dernier pulse à âge ≤ période. La coïncidence sur une bougie est une simultanéité de la grille, pas une preuve d’ordre intrabougie ou de réception parallèle. On évite d’ajuster une stratégie sur la seule rencontre sans couverture ; si on veut conserver le rythme comme contexte parmi d’autres, il faudra un test sur un support plus large. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Détail par polarité](metrics.json). Réserve fermée.
