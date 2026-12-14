# VALID — Le nul doit respecter les régimes, le score doit pouvoir bouger

Simulation, 32 répétitions. La table rétrospective donne environ 70 % de précision équilibrée sur les deux scénarios, avec et sans information additionnelle dans le bit. L'hypothèse nulle de ce test porte sur l'information **au-delà du régime**, pas sur l'information totale.

| Scénario | Oracle | Rejet naïf (blocs entre régimes) | Rejet conditionnel (blocs dans chaque régime) |
|---|---:|---:|---:|
| Aucun signal du bit | 70,09 % | 32/32 | 0/32 |
| Bit réellement informatif (±12 points) | 70,21 % | 32/32 | 0/32 |

Le témoin naïf détruit le régime et rejette même lorsque le bit n'apporte rien. Le témoin stratifié élimine ce faux positif, **mais ne détecte pas non plus le contrôle positif avec cette statistique**. Le bit modifie les probabilités sans franchir le seuil dans la plupart des cellules : dans le régime bas, 18 % et 42 % restent sous 50 % ; dans le régime haut, 58 % et 82 % restent au-dessus. Recommandation : si l'objet est l'information conditionnelle, utiliser une perte probabiliste et un comparateur régime seul ; si l'objet est la précision directionnelle, exiger des décisions changées. Ne pas interpréter le non-rejet comme une absence d'information. Aucun test de marché, ni décision sur CUT/TWIN.

Protocole `0b3392877a3e6e91d076c244294565878194bb9f`. Rejeu : `OPENBLAS_NUM_THREADS=1 python run.py`.
