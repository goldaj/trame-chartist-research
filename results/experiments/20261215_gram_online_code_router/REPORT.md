# GRAM — un routeur libre de changer ne détecte pas instantanément le nouveau régime

Test synthétique, 131 072 prédictions par scénario. Le décodeur actualise ses poids après chaque symbole observé et peut suivre une autre règle à chaque prévision. Il ne voit ni la règle génératrice ni la réponse d’avance.

| Régime simulé | Mélange fixe, bits/symbole | Routeur probabiliste, bits/symbole | Précision fixe / routeur |
|---|---:|---:|---:|
| Alternance par blocs de 32 | 0,904 | **0,818** | 60,51 % / **73,25 %** |
| Alternance par blocs de 2 | **0,897** | 0,991 | **61,06 %** / 59,66 % |
| Stationnaire P | 0,945 | 0,753 | 55,97 % / 78,32 % |
| Bruit équitable | **1,158** | 1,209 | 50,14 % / 49,90 % |

Le repère stationnaire pertinent est aussi P seul : **0,720 bit** et 80,11 %, devant le routeur. Pour le bruit, la pièce équitable de référence donne **1 bit** sans direction, devant tous les menus de règles testés. Sur blocs de 32, le routeur fait **0,973 bit durant les huit premiers symboles**, contre 0,900 pour le mélange fixe, puis **0,766** contre 0,905 pendant les 24 suivants. En moyenne il accorde 49 % de poids à la règle génératrice au début et 84 % plus tard. Le choix dur donne la même direction que le mélange adaptatif pondéré, mais coûte plus en bits (0,856 sur blocs 32) : mieux vaut garder la probabilité lorsqu’il faut tenir compte de l’incertitude.

Pour TRAME : autoriser une bascule à chaque origine est indispensable pour la question de Jason, mais il faut mesurer **à quelle vitesse on reçoit des preuves qui justifient la bascule**, et opposer un mélange fixe et le meilleur expert résistant. Un score d’oracle (ici connaissant le régime, pas les réponses) ne compte pas ce retard. Ne pas transposer les pourcentages synthétiques au BTC, ni corriger les cours avec ce modèle. [Protocole](PROTOCOL.md), [chiffres appariés par chemin](metrics.json), `python check.py`. Inversion et mutation future vérifiées.
