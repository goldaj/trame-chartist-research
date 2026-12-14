# VALID — la confiance des voix opposées ne suffit pas à corriger le repère

Menu : sept experts H et cinq J après exclusion de J1-719 par la règle d'amorçage, sans lire les cibles pour choisir les experts. Décision libre à chaque origine. Le modèle apprend en 2017–18 à séparer désaccord utile et désaccord nuisible, puis rejoue en 2019–21. Toutes les valeurs test sont sur mêmes heures/jours.

| Bras | H+1 (26 279 h) | J+1 (1 095 j) |
|---|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % |
| Majorité | 55,957 % | 55,318 % |
| Somme des confiances sans logistique | 55,497 % | 53,687 % |
| Modèle avec marge du repère seule (+ signe) | 55,964 % | 55,062 % |
| + Nombre de voix et couverture | 55,979 % | 53,547 % |
| + Force des voix opposées | 55,945 % | 55,116 % |
| Oracle du même menu, connaît la réponse | 87,622 % | 85,892 % |

Avec les marges, H change **244** directions (118 réparations, 126 dégâts) et J en change **24** (13 et 11). Face au repère, IC95 % par mois **[−0,132 ; +0,094] pts** à H, **[−0,927 ; +1,038] pts** à J. La variante frugale H, nombre de voix sans force, ne gagne que +0,015 point et son intervalle inclut zéro. Aucune variante retenue. La version J riche n’atteint même pas la majorité J. L’écart oracle montre que les **signes** sont disponibles ; il ne valide pas les marges comme moyen de choisir à l’avance.

Les 12 803 désaccords H et 535 J d’amorçage ont des labels strictement clôturés avant la première origine test. Marges normalisées sur TRAIN, aucune inversion lorsque tous les experts suivent le repère ; aucune ouverture de la réserve. Ce test n’établit pas l’horodatage de réception de chaque variable des modèles archivés. Suite : comparer à la source une information qui n’est ni leur marge ni une transformation du même signal, sans retoucher ce score.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=$PWD/deps python dissent_margin_router.py RACINE REGISTRE.json SEUILS.json` avec le registre et la carte du seuil épinglés dans le [protocole](PROTOCOL.md).
