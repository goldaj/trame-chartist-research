# GRAM · ROUTESHAPE et témoin à persistance locale

L'égalité des durées observée sous bruit uniforme ne survit pas à un signal ordinaire de premier ordre. Pondérer exactement les 4 096 mots binaires de longueur douze selon la probabilité de répétition 25, 50 ou 75 %, et garder l'algorithme de précédent mot clos et la censure à six pas. Ajouter un témoin causal : choisir RUPTURE si les deux **dernières lettres brutes** avant le départ étaient égales, et ÉCHO sinon ; il ne consulte pas les mots précédents.

| Persistance des signes | Fréquence de clôture adaptative | Alternance fixe | Deux dernières lettres |
|---:|---:|---:|---:|
| 25 % | 82,53 % | 89,12 % | 87,28 % |
| 50 % | 97,71 % | 97,71 % | 97,71 % |
| 75 % | 95,61 % | 92,49 % | 92,28 % |

Ce sont les fréquences pondérées parmi les tokens terminés ou censurés dans les fenêtres de douze lettres ; les fragments encore ouverts en bord de fenêtre sont exclus de ce ratio. La fréquence de choix RUPTURE varie elle aussi ; un test marché doit rapporter les deux couvertures et comparer à la fois au témoin de deux dernières lettres et à une route calibrée sur TRAIN pour apparier fréquence des choix et durées, plutôt que présenter l’égalité synthétique comme générale. Le routeur fixe la règle avant sa première lettre, sans modification de l’histoire. Pas de score BTC, ni de nouvelle grammaire comptée pour cet audit. Rejeu `node research/trame_parallel/gram_routeshape_markov_control.js`.
