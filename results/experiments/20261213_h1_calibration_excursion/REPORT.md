# H1 · Ponctuer les erreurs passées de CUT n’améliore pas sa direction

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : archive CUT épinglée, `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python check.py`. Huit étiquettes passées closes strictement avant l’origine. L’inventaire des résidus est égal avant/après rotation ; la fixture sépare la syntaxe, et les mutations du futur horaire et des labels de score dans les plis ne changent pas les calculs concernés.

| Bras sur 43 800 origines, 42 375 ajustables | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Marges seules | 55,741 % | 0,245646 | 87 / 75 |
| Marges et ponctuation réelle | 55,653 % | 0,245658 | 197 / 223 |
| Marges et ponctuation tournée | 55,650 % | 0,245669 | 209 / 237 |

24 998 fenêtres ont au moins un passage ; 35 064 signatures changent face à la rotation, et les champs de ponctuation réelle déplacent 344 décisions face aux marges. Écart réel − rotation **+0,003 pt**, IC95 mois [−0,097 ; +0,108] ; réel − marges −0,088 [−0,168 ; −0,007] ; réel − CUT −0,062 [−0,138 ; +0,018]. Ne pas retenir l'avance minime des marges sur CUT sans confirmation, notamment le Brier n'est pas meilleur. Aucun accès à la réserve.