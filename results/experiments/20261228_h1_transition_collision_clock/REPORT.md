# Collision de transitions H+1 : changement de découpe sans changement utile de décision

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 archives natives SHA-256 vérifiées ; 8 740 origines TRAIN, deux fenêtres DEV de 1 444 heures chacune. 20 évaluations. 32805 tests de mode, 262440 contrôles de préfixe, 2581 clôtures exactement décalées, sans traverser un trou.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55,058 % | 56,932 % |
| AGE | 54,991 % | 56,932 % |
| LENGTH | 55,048 % | 56,932 % |
| EMIT | 55,048 % | 56,932 % |
| DIRECTED | 55,053 % | 56,932 % |
| UNDIRECTED | 55,058 % | 56,932 % |
| VERTEX | 55,058 % | 56,932 % |
| FIX4 | 55,058 % | 56,932 % |
| CLOCK-LAG | 54,981 % | 56,932 % |
| TOKEN-LAG | 54,914 % | 56,932 % |

DIRECTED ferme 319 puis 318 mots (différence des cumuls aux extrémités, premier jour non compté), UNDIRECTED 395/399, VERTEX 405/401, FIX4 361/361. Le token dirigé diffère du non orienté sur 1 153/1 444 puis 1 231/1 444 heures ; par rapport au calendrier décalé à contenu frais, 578 puis 668. Pourtant DIRECTED ne change que six décisions en première fenêtre, trois réparations et trois dommages, zéro en seconde. Aucun bras n'améliore le nombre brut de réponses correctes sur aucun lot. **Tous les neuf bras enrichis reproduisent exactement LAST en novembre–décembre**, alors que les frontières diffèrent. Fixe et sommet reproduisent également LAST en août–septembre. Le témoin à durée exacte ne démontre aucun effet de frontière, borne contre FIX4 −0,123 pp puis 0. Les champs historiques de désaccord dans le JSON portent encore les noms BORDER/MIRROR/ANTI du banc réutilisé : ils désignent ici DIRECTED/UNDIRECTED/VERTEX respectivement. Aucun ajustement après observation.

Comparaison appariée locale, CUT de référence non apparié. Ni promotion ni ouverture de réserve 2022–2026. Aucune valeur brute de prix, décision individuelle ou poids publié.
