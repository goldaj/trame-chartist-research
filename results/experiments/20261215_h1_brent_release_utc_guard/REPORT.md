# H1 · L’arrivée d’un lot Brent ne relève pas CUT

Horloge conservatrice du [premier millésime ALFRED](../20261215_world_brent_initial_vintage_clock/REPORT.md), deux minuits UTC de garde. Fenêtre de 24 h après admission, avec 52, 50 et 53 éditions distinctes en 2019, 2020 et 2021. Aucun cours de lot présumé visible avant ce bord. Retour exact à CUT sur le reste de chaque année.

| Bras | 2019 | 2020 | 2021 |
|---|---:|---:|---:|
| CUT | 57,282 % | 56,819 % | 53,813 % |
| Calendrier du lot | 57,177 % | 56,864 % | 53,824 % |
| Calendrier + dernier prix relatif | 57,177 % | 56,864 % | 53,824 % |
| Forme interne | 57,210 % | 56,817 % | 53,779 % |
| Forme interne retardée de 24 h | 57,270 % | 56,669 % | 53,699 % |

Le dernier prix ne relève pas le calendrier en précision équilibrée. La forme n’améliore aucune des trois années et tous ses IC95 bloc par rapport à CUT incluent zéro. Sa fenêtre concerne 1 248 / 1 200 / 1 271 heures observées, mais seulement les 52 / 50 / 53 éditions indiquées, pas autant d’événements indépendants. Le témoin à +24 h n’est pas à support temporel égal et ne sera pas utilisé pour revendiquer un effet de causalité. Aucun prix ou résultat individuel diffusé.

Rejouer au sein du corpus pré-2022 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/DCOILBRENTEU_4.zip`. Empreintes et métriques agrégées seules publiées ; vérification par mutation de publications futures et repli effectué, réserve fermée.
