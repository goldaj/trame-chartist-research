# J+1 : la mémoire asymétrique des erreurs ne dépasse pas TWIN

En apprenant avec 1 357 origines de 2017–20, les trois variantes restent sous TWIN sur les **365 mêmes jours de 2021** :

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN local | **55,698 %** | **0,249911** |
| Profil, taux d'erreur agrégé | 50,963 % | 0,251958 |
| Profil + écart récent des erreurs hausse/baisse | 53,532 % | 0,251310 |
| Profil + même écart retardé de 32 jours | 53,745 % | 0,251486 |

L'écart récent récupère **+2,569 points** du profil appauvri, mais reste **−2,166 points** sous TWIN (14 réparations, 22 dégâts). Par rapport au témoin retardé : **−0,213 point**, IC95 % apparié [−2,362 ; +2,170] points. Une victoire contre le profil seul n'est pas une amélioration du repère, et rien ici n'indique que l'information doit être récente.

Le contrôle par inversion des verdicts futurs confirme que les caractéristiques à l'origine étudiée restent inchangées. Le résultat ne mesure pas toutes les méthodes adaptatives : seulement cette mémoire à 32 verdicts par classe, ces coefficients, et ce découpage historique. Nous ne changeons ni le seuil ni TWIN ; réserve fermée.

Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <TWIN.npz>`.
