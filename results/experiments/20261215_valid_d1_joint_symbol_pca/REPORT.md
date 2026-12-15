# VALID : le même budget de décodeur ne profite pas du symbole conjoint

Le symbole code deux relations d’intervalles sans perte. On compare sur trois années cinq possibilités par relation, 25 mots possibles, rendus par quatre axes plus le même tronc de trois champs. Les axes sont ajustés sans labels sur le TRAIN. La version orientée réserve un de ces axes au produit croisé. Une catégorie non observée est neutralisée : une origine en 2019, une en 2020, aucune en 2021.

| Année | TWIN | Quatre champs d’origine | Quatre axes de variance | Un axe orienté + trois axes de variance |
|---|---:|---:|---:|---:|
| 2019 | 52,50 % | 53,02 % | 51,85 % | 52,62 % |
| 2020 | 56,65 % | 60,095 % | 57,38 % | 57,64 % |
| 2021 | 55,70 % | 54,08 % | 53,00 % | 53,22 % |

Les quatre axes de variance expliquent 51–54 % de la variance catégorielle sur TRAIN mais laissent 68–84 % d’erreur relative dans la reconstruction du produit croisé **par projection orthogonale**. Réserver un axe le restitue exactement, au prix de quatre à cinq points de variance expliquée. La version orientée améliore légèrement la version par variance seule sur chaque année, mais reste en dessous de la grammaire d’origine, et son écart à celle-ci est incertain (en 2020 −2,46 points, IC [−5,78 ; +1,24]). Elle change 42 décisions en 2020, malgré des symboles tous reconstructibles au niveau du stockage. Son Brier 2021 (0,248822) est meilleur que TWIN (0,249911), pas sa direction. **Ne pas confondre garder un symbole, conserver une interaction et la rendre utile en prévision.**

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json), avec hashes des champs et coefficients. Même dossier d’entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Pas d’ajustement des seuils ni variation de capacité totale ; aucune réserve ouverte ni publication par cas.
