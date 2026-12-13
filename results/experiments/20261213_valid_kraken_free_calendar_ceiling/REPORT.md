# Premier du mois : utile pour qualifier le signal, insuffisant pour porter la performance
Même si les **30 premiers de mois** pré-2022 étaient tous récupérés et si toutes leurs erreurs étaient réparées sans rien dégrader, la couverture directe plafonnerait à **56,421 % H+1** et **55,326 % J+1** sur les cohortes complètes. Elle n'atteint pas 60 % même en restreignant le calcul à l'ère où l'archive pourrait exister : **57,184 %** et **57,566 %**. Ce sont des plafonds oracle, pas des prévisions.

| Validité hypothétique après la journée échantillon | Plafond H+1 (43 800 h) | Plafond J+1 (1 826 j) |
|---|---:|---:|
| Directe seulement | 56,421 % | 55,326 % |
| +1 jour | 57,134 % | 55,928 % |
| +3 jours | 58,531 % | 57,317 % |
| +7 jours | 61,399 % | 60,419 % |

À +7 jours, pour atteindre 60 % sur la cohorte complète sans aucune nouvelle erreur, il faudrait récupérer **75,4 %** des corrections pondérées accessibles à H+1 et **92,9 %** à J+1. Une moitié du gain oracle ne donnerait que **58,557 %** et **57,470 %**. Rien ne prouve que le signal persiste : prolonger le masque simule seulement où il pourrait intervenir. Le 15 du mois donne des plafonds voisins pour accès direct (56,399 % et 55,258 %) ; le problème est d'abord la densité, pas une particularité du premier. Conséquence : garder le CSV gratuit comme banc d'essai de la grammaire et de l’horloge, puis qualifier une source historique plus dense si le test local promet réellement des corrections. Aucune souscription nécessaire pour ce contrôle.

Deux lectures identiques : [protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Références globales inchangées CUT 55,714 % et TWIN 54,521 %, réserve fermée. Une seule journée Kraken complète est actuellement vérifiée, loin de l'hypothèse optimiste de 30 jours.
