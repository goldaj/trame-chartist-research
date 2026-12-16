# J+1 — Dater le dernier équilibre ordinal n’améliore pas le compteur

| Bras | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Direction du déplacement seul (correcteur) | 57,765 % | 51,751 % |
| + nombre d'égalités du parcours ordinal | 58,107 % | 52,848 % |
| + âge ordinal | 56,560 % | 49,680 % |
| + âge après rotation 8 h | 54,493 % | 52,662 % |

L'âge modifie la représentation par rapport à la rotation sur 188/366 et 198/365 jours, mais son apport au compteur est de −1,547 [−6,270 ; +2,715] puis −3,168 [−7,172 ; +0,847] points (IC mensuels appariés). Face à TWIN, 31 corrections contre 35 dégradations puis 19 contre 41. Le Brier monte avec l'âge (0,24335 vs 0,24179 ; 0,25353 vs 0,25311). L'effet apparent face à la rotation s'inverse entre les deux années ; ne pas promouvoir. Une égalité du compte n'est pas un retour au prix d'ouverture.

1075 origines d'initialisation, même repli/paramètres, aucune exclusion sur les fenêtres test. Contrôle UTC local passé sur trois journées tests dont changements d'heure, collision artificielle et mutation du label futur passées. Rejouer depuis la racine des données gelées : `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py`, chemins adaptés au rangement ; épinglage vérifié dans le script. Corpus H1 pré-2022 (empreinte numérique ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546). Réserve fermée ; aucun résultat confirmatoire.