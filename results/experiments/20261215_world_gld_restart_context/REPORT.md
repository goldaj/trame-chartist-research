# GLD : le contexte de reprise ne gagne pas sur les deux périodes

Cible autonome : prochaine séance GLD, pas direction BTC. Comparaison aux mêmes dates que le pilote pool, avec horloge civile de séances déjà observées. Les 1 257 séances 2014–18 comprennent 260 reprises après au moins trois jours civils et 252 origines vendredi ; les 756 séances 2019–21 en comptent 156 et 149. L'étiquette suivante n'alimente aucun prédicteur et le test de troncature des dates confirme la causalité du contexte.

| TRAIN | Test | Simple | Calendrier | Interactions exactes | Témoin ancien |
|---|---|---:|---:|---:|---:|
| 2005–08 | 2014–18 | 49,55 % | 49,84 % | 49,94 % | 50,09 % |
| 2005–08 | 2019–21 | 51,67 % | 48,53 % | 50,12 % | 48,63 % |
| 2010–13 | 2014–18 | 51,12 % | 51,45 % | 51,84 % | 53,52 % |
| 2010–13 | 2019–21 | 51,23 % | 51,10 % | 52,22 % | 48,84 % |
| Pool des deux | 2014–18 | 52,11 % | 51,32 % | 51,39 % | 51,67 % |
| Pool des deux | 2019–21 | 50,45 % | 49,09 % | 52,51 % | 48,08 % |

Pour le pool tardif, +4,43 points face au témoin décalé, intervalle [2,13 ; 6,91], mais +2,06 face au simple, intervalle [−1,88 ; +5,94]. Dans le premier test, le pool perd face aux deux. Le plan ne valide donc pas de gain généralisable. L'indice est plus convaincant contre le témoin volontairement retardé que contre un modèle simple, utile avertissement méthodologique. Pas d'ouverture de réserve ni de redistribution de prix.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-GLD-pool/check.py> <archive-GLD-pré2022>`. Voir [protocole](PROTOCOL.md) et [métriques](metrics.json).