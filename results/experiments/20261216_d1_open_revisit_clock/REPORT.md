# J+1 — Les retours vers l’ouverture aident en 2020, pas en 2021

Une clôture horaire qui rentre dans une bande de ±0,10 % autour de l’ouverture après avoir été dehors compte comme une entrée. Sur 366 puis 365 cibles, 201 puis 163 jours antérieurs comportent au moins une entrée. La rotation de l’horloge change la tranche de dernière entrée dans 167 puis 147 cas. L’amorce chronologique contient 1 075 jours ; mémoire effective de 180 jours.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par côté et déplacement signé | 57,765 % | 51,751 % |
| Avec nombre d’entrées | **59,726 %** | 50,147 % |
| Avec tranche de dernière entrée | 57,126 % | 50,736 % |
| Avec tranche tirée de l’horloge tournée | 58,094 % | 50,736 % |

Le nombre d’entrées seul gagne +3,074 points en 2020, mais son intervalle mensuel va de −0,896 à +7,088. En 2021 il recule de −5,550 points, intervalle [−8,431 ; −2,844]. Le Brier s’améliore en 2020 puis se dégrade en 2021. L’âge de la dernière entrée ne bat pas le témoin d’horloge décalée. Ne pas promouvoir le score proche de 60 % : il ne se répète ni face à TWIN ni face au modèle de déplacement seul. Aucun seuil atteint.

Précontrôle UTC, empreintes et mutation du label futur vérifiés ; fixture à deux chemins d’arrivée. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
