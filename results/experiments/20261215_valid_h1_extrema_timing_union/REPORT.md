# BTC H+1 : les dates fraîches élargissent un oracle mais dégradent la décision directe

Cibles, origines, seuils, CUT et couverture du monitoring sont identiques (8 760 puis 8 759 heures). Le déplacement d'une heure ajoute une fenêtre valide en TRAIN 2019 (8 755 à 8 756) ; on compare les deux relectures publiées, pas un fit à masque TRAIN strictement identique. 

| Monitoring | Oracle CUT + contrôles des deux horloges | Avec dates des deux horloges | Uniquement dates fraîches / retardées / communes |
|---|---:|---:|---:|
| 2020 | 59,155 % | 60,816 % | 115 / 20 / 11 |
| 2021 | 56,806 % | 57,981 % | 89 / 8 / 6 |

Le choix qui connaît la réponse peut profiter des changements. En direct, passer aux dates fraîches dégrade les dates retardées de **0,251 puis 0,306 point** : 247 réparations pour 270 dégâts, puis 236 pour 263. Le seul dépassement de 60 % dans ce test est rétrospectif et non répliqué. Aucun changement de référence, aucune promotion, réserve intacte.
