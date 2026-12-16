# J+1 — Le filtre CFTC n’améliore pas le sélecteur ; le témoin est meilleur

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression non filtrée | 60,260 % | 51,417 % |
| Pression lorsque la source est admissible, sans utiliser son signe | 60,628 % | 51,163 % |
| Pression si progression du net CFTC | **59,338 %** | **52,300 %** |
| Témoin : progression de l’édition précédente | 61,168 % | 53,410 % |

Le filtre nominal (clé `inversion` dans les agrégats, nom hérité du wrapper) perd face au témoin avec retard chaque année. Sur le même lot exploratoire 2020 que la pression, deux contrôles franchissent ponctuellement 60 %, dont le témoin à vieille édition ; ils perdent ensuite tous deux face à TWIN. Ces franchissements sont des contrôles négatifs gelés, non des candidats promus et non une preuve d’apport des nouveaux chiffres CFTC. Le candidat nominal a 22 réparations et 15 dégâts en 2020, puis 9 réparations et 21 dégâts en 2021. Écart vs TWIN 2021 −3,398 points [−6,281 ; −0,384].

324 puis 340 origines admissibles, mais seulement 47 et 50 éditions, respectivement ; actives par le signe sur 161/191 jours, témoin 171/194. Repli TWIN en cas de non-admission. Toutes les valeurs publiées ici sont agrégées. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`. Source CFTC `e54d34d2506cafa5266910eefa3a443184c45d7d7c1da1a54a33afe738711963`, admission vérifiée par `research/s3r_exotic/cotmargin_h1_272.py` (SHA-256 `0908e8f0eb4f60fb53c4794cc0d8136572cd4d08bf77b20eab77e5b332bad1f6`). Précontrôle D1 et tests de disponibilité passés. Aucun accès à la réserve.
