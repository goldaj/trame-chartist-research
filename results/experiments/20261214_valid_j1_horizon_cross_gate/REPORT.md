# VALID · La prévision H+1 n’aide pas à choisir entre experts J+1

Protocole préalable 4ed8d2742722994c224f01b6cb0c0a48cbefaa1e. 684 cas TRAIN et 1 028 désaccords MONITOR appariés sur 1 095 jours. H+1 signifie **la prévision de l'heure suivante calculée à l’origine du jour**, jamais la direction qui sera observée. Elle est d'accord avec TWIN sur 700 désaccords appariés, contre 496 pour son témoin d'une journée plus ancien. Cette cohérence entre prévisions n’implique pas que la prochaine direction soit prévisible.

| Routage sans calendrier imposé | BA | Réparations / dégradations |
|---|---:|---:|
| TWIN gelé | 55,062 % | — |
| Sens TWIN, marge et nombre de dissidents | 54,302 % | 22 / 30 |
| + prévision H+1 à la même origine | 53,751 % | 23 / 37 |
| + prévision H+1 ancienne de 24 h | 53,340 % | 58 / 75 |

Le témoin de même budget stratifié atteint ou dépasse la règle H+1 actuelle dans 87,4 % des tirages ; son AUC est 0,493. Les résultats par année dans le fichier sont également sous TWIN. Aucun avantage de routage, même lorsque celui-ci peut changer à chaque origine. Il faut une information qui reconnaît les erreurs du modèle, pas seulement une deuxième prévision corrélée. Aucun score unitaire ni réserve.
