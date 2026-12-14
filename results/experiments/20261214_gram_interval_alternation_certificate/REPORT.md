# Quand deux horloges se chevauchent, la plage d’alternance ne dit pas tout

Sur les 100 configurations préspécifiées, les six fenêtres ont toutes une heure commune : les 20 intercalages sont réalisables dans tous les cas, et aucune configuration n'impose un compte. Le tri par bornes basses et hautes concorde toujours parce qu’on ajoute la même durée à chaque borne. C’est un témoin dégénéré et non une confirmation.

Contrôle diagnostique supplémentaire, explicitement élargi à des débuts de 0 à 5 mais mêmes fenêtres de largeur deux : **62 720** ordres sur **3 136** configurations, aucun écart entre faisabilité gloutonne et référence exhaustive. Seulement 56 configurations imposent un chiffre. En utilisant des conventions opposées par flux (A tôt/B tard puis A tard/B tôt), 1 146 configurations ont le même compte pour les deux essais ; **1 090 (95,11 %)** restent ambiguës malgré cet accord.

**58 cas ont des trous dans l’ensemble faisable.** Exemple : A commence dans [0,0,1] et B dans [3,3,4], chaque borne haute étant le début +2. Les nombres possibles d’alternances sont **{1,3}**, pas tout l’intervalle [1,3]. L’algorithme de certification est exact pour un ordre donné : l'attribution au plus tôt ne peut être rendue plus précoce par aucun autre choix, donc dépasser une borne haute l'invalide ; sinon les timestamps construits sont un témoin.

Reproduction : `node fixture.cjs` et `node fixture.cjs --wide`. La largeur doit provenir d'une borne réellement attestée sur les horloges, non d'une hypothèse de synchronisation. Ne pas traiter les possibilités comme des probabilités ou rejouer un ordre reconstruit avant la disponibilité des paquets. Ni marché ni score directionnel.
