# VALID : le token exact apporte des directions différentes, pas un routeur éprouvé

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [comptes](metrics.json) · [cohortes et scripts amont](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Les deux scripts amont en argument sont ceux du rejeu H1 exact. Le JSON publié extrait `coverage` et `direction_menu` du résultat.

| Précision directionnelle équilibrée / oracle rétrospectif | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT seul | 57,27 % | 55,31 % |
| CUT + mouvement figé | 74,68 % | 64,47 % |
| Oracle ci-dessus + adaptation du biais | 79,40 % | 65,66 % |
| Oracle de base + adaptation complète du mouvement | 79,84 % | 68,79 % |
| Oracle de base + biais + mouvement complet | 81,57 % | 69,08 % |
| Oracle de base + biais + mouvement complet + récurrence complète | **82,31 %** | **70,50 %** |

L’adaptation complète apporte **378 / 606** corrections inaccessibles à CUT, au mouvement figé et au biais seul. En ajoutant aussi la récurrence, il en reste **48 / 157** strictement propres au mouvement complet. Les cinq vecteurs de décisions sont distincts, ce qui ne veut pas dire cinq familles indépendantes. Par rapport au menu de base, l’ajout du mouvement complet donne **+5,16 points** en 2018–19, au-dessus des 512 rotations appariées dont la médiane est +4,73. En 2020–21, **+4,32 points**, et 62/512 rotations font au moins aussi bien (médiane +4,21). La diversité de l’adaptation est réelle dans les sorties, sa localisation utile ne se réplique pas clairement. Les témoins font partie du diagnostic rétrospectif, pas du menu admissible.

Les experts softmax seuls restent sous CUT en direction. **On n’a ni sélecteur démontré ni prévision confirmée au-dessus de 60 %.** Les deux cohortes sont historiques, l’annonce de clôture est supposée disponible au moment nominal dans ce rejeu ; un stress séparé doit vérifier le cas d’une réception tardive. Réserve 2022–2026 fermée.
