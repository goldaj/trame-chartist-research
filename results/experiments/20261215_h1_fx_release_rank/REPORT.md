# H1 · Le rang EUR/USD ne surpasse pas CUT de façon stable

Premières diffusions [ALFRED DEXUSEU](https://alfred.stlouisfed.org/series/downloaddata?seid=DEXUSEU), délai conservateur de deux minuits UTC puis fenêtre de 24 h. 52/53/52 éditions distinctes dans les lots tests 2019/2020/2021, 1 248 / 1 272 / 1 248 heures activées. Le rang de début et de fin compare chaque point aux cinq observations qui étaient déjà publiées avant le lot, jamais à un futur fixing.

| Bras | 2019 | 2020 | 2021 |
|---|---:|---:|---:|
| CUT | 57,282 % | 56,819 % | 53,813 % |
| Calendrier | 57,339 % | 56,706 % | 53,825 % |
| Calendrier et écart EUR/USD | 57,339 % | 56,706 % | 53,825 % |
| Calendrier et rangs | 57,249 % | 56,741 % | 53,848 % |
| Rangs retardés d’un jour | 57,099 % | 56,809 % | 53,788 % |

Le petit avantage des rangs en 2021 (+0,035 point ; 14 réparations/11 dégradations) disparaît sur les deux autres lots et l’IC95 de 2021 inclut zéro [−0,079 ; +0,152] point. L’écart de prix ne change aucune direction par rapport au calendrier seul. Le décalage d’un jour change le support temporel, pas les horaires de l’expérience. Aucune réserve ni valeur individuelle diffusée.

Rejouer au sein du corpus `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/DEXUSEU_4.zip`. Repli CUT vérifié ; mutation d’une future publication sans effet sur le passé.
