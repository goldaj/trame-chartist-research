# H+1 — factoriser exactement le résidu cyclique

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/eb751762a01e74b41de8dc6c8a348d957b347ae9). Sur K4, chaque arête parcourue bascule deux degrés ; seules les extrémités d'un trajet peuvent rester impaires. Fixer le syndrome (0 ou une paire) et les trois arêtes hors arbre étoilé détermine les trois arêtes de l'arbre par les degrés des sommets non centraux. Le centre suit automatiquement la parité globale. Il y a 7×8=56 masques admissibles, et les 8 autres ont les quatre degrés impairs. Ce résultat porte sur la structure, non sur la probabilité des prochains cours.

16 384 fixtures, 64 masques vérifiés, 2 882/2 882 codes DEV reconstruits, 16 SHA, 8 737 TRAIN, 1 441+1 441 DEV. 98 codes LAST×masque observés sur TRAIN. Deux sorties identiques SHA256 7dc3187ed07663fbaf514c5e0809abaf84465a29bfe135b21f44838915ca6118. LAST et PARITY reproduisent les scores précédents à l'identique.

| Bras | Août-sept. BA % | R/H vs LAST | Borne Δ pp | Nov.-déc. BA % | R/H vs LAST | Borne Δ pp |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| PARITY | 54.630 | 30/36 | -1.313 | 57.271 | 44/39 | -0.582 |
| LEGAL | 54.630 | 30/36 | -1.313 | 57.271 | 44/39 | -0.582 |
| SYNDROME | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| CYCLE | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| FACTOR | 54.666 | 2/8 | -0.914 | 56.627 | 3/7 | -0.559 |

LEGAL a exactement les mêmes décisions que PARITY : enlever huit masques impossibles n'est pas une nouvelle information. Chaque facteur isolé reproduit LAST. Le produit conditionnel FACTOR modifie 10 décisions dans chaque fenêtre mais perd 6 puis 4 bonnes réponses nettes. Borne face à PARITY −0,945/−1,682 pp. Le syndrome nul représente 854/1 441 et 839/1 441 origines (dernier mot connu, pas événement de retour au moment présent). Le produit n'est pas une indépendance démontrée ; déconseillé de retuner ce modèle. **12 évaluations (dont 4 replays LAST/PARITY), aucune promotion, aucune ouverture de réserve.** Rejouer run.py avec les quatre répertoires natifs, pas de prix ni de poids publiés.
