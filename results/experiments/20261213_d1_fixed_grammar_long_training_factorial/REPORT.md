# J+1 · La chute avec l’historique long venait surtout de la normalisation

Sur les mêmes **365 jours 2021**, le témoin TWIN est à **55,70 %**, la tête entraînée en 2020 seul à **56,66 %**. Les deux résultats précédents sont reproduits exactement. Avec **1 461 jours** d'entraînement dans les quatre bras :

| Normalisation choisie avant 2021 | Ridge fixe 20 | Même pénalisation par jour que le témoin court |
|---|---:|---:|
| Moyenne et dispersion de 2017–20 | 52,48 % | 52,73 % |
| Moyenne et dispersion de 2020 | 55,70 % | 55,67 % |

Rétablir l'échelle de 2020 regagne **3,22 points** à pénalisation fixe sur ce lot. En revanche, aucun bras long ne dépasse TWIN de manière convaincante et il reste environ **un point** sous le témoin court. Pour le bras apparié sur les deux facteurs, écart contre court **−0,99 point**, IC95% apparié **[−7,36 ; +4,13]**. Corriger la baisse brute retire l'argument selon lequel les années supplémentaires seraient à elles seules responsables des quatre points perdus.

L'intercept est fixé à zéro **dans l'espace centré**, donc le changement des moyennes déplace implicitement l'origine du correcteur dans les unités brutes. Les moyennes et les dispersions changent ensemble ici ; ne pas leur attribuer séparément le résultat. Précontrôle UTC, six archives SHA vérifiées et deux relectures CPU identiques. Aucun modèle promu, aucun accès à la réserve ni export par origine. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).