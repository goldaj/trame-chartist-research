# J+1 · Un arbre n’extrait pas davantage du même mot à corde

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Quatre corrections de résidu sur le **même front figé** : 249/266 émissions et 366/364 cas évalués, repli TWIN ailleurs. Comparaison linéaire et non linéaire à budgets modestes, avec et sans champs du token.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | **55,838 %** |
| Ridge, marge/signe seuls | 56,843 % | 54,972 % |
| Ridge, + token | 52,355 % | 54,667 % |
| Arbre, marge/signe seuls | **56,959 %** | 55,240 % |
| Arbre, + token | 55,483 % | 51,918 % |

L’architecture peut changer le résultat sans sauver le signal : le petit arbre complet perd **3,322 points** en 2021 par rapport à son témoin sans contenu, avec 19 réparations et 33 dommages vs TWIN. En TRAIN 2020 seulement, l’arbre complet atteint 54,999 %, meilleure valeur que son propre témoin à 54,654 % mais sous TWIN 55,838 %, borne du gain contre TWIN −6,518 points. Aucun gain stable, pas de changement de seuil. Le résultat ne réfute pas d’autres familles de grammaire ou de modèles. UTC et invariance du préfixe vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas individuel ni réserve.
