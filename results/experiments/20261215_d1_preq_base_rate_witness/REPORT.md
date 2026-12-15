# J+1 — Un compteur d’amplitude à 90 jours absorbe l’essentiel du gain top-1

En 2018–19, Intervalles en ligne prédit correctement le token exact dans 33,15 % des cas, contre 29,32 % pour sa version gelée. Le nouveau témoin, qui se contente de compter les amplitudes déjà connues des 90 derniers jours pour chaque sens, atteint **32,60 %**. L’avantage propre de la grammaire en ligne n’est plus établi sur ce critère.

| Période | Grammaire | Compteur 90 j | Grammaire en ligne | IC95 % du delta top-1 (points) | Gain de log-loss |
|---|---|---:|---:|---:|---:|---:|
| 2018–19 | Intervalles | 32,60 % | 33,15 % | -2,61 à 3,96 | 0,01103 |
| 2018–19 | Volume signé | 32,60 % | 32,74 % | -2,63 à 3,41 | 0,02602 |
| 2020–21 | Intervalles | 30,23 % | 31,60 % | -2,72 à 5,59 | -0,00652 |
| 2020–21 | Volume signé | 30,23 % | 30,51 % | -3,56 à 3,97 | -0,00382 |

730 puis 731 jours évalués ; fenêtre paire disponible de 70 à 90 observations, médiane 90. Aucun gain de token exact statistiquement établi contre ce témoin. En 2018–19, Volume signé réduit cependant la perte de probabilité de 0,02602 (IC [0,00157 ; 0,05211]) : possible information fine sur l’amplitude, sans réplication en 2020–21. Pour Intervalles la log-loss récente est moins bonne que celle du compteur à 90 jours. Comme les probabilités de sens proviennent toutes de TWIN, les écarts de log-loss du token sont exactement des écarts de log-loss conditionnelle d’amplitude. Les décisions de sens restent identiques.

**Suite :** garder le compteur causal comme référence compétitive pour l’amplitude. Ne pas attribuer le gain absolu de la boucle « prédire → noter → apprendre » à la complexité de la grammaire sans la comparer au compteur. Ce test n’optimise pas la durée, ne touche pas à la réserve et ne conclut rien sur le trading.

[Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Depuis la racine du panel : `python check.py BASE.py NATIVE.py`, parents épinglés par empreinte dans le script.
