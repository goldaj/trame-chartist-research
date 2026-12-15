# VALID J+1 — Trois grammaires faibles seules, mais des corrections distinctes

Les scores et dates des trois modèles parents sont reproduits : boucle prix-volume, heures miroirs, désaccord minute-heure. Leurs grammaires donnent **62 puis 55 corrections** que leurs troncs agrégés n’offrent pas, soit un potentiel rétrospectif additionnel de **8,50 puis 7,40 points** en précision équilibrée.

| Même lot | 2018–19 (730 j) | 2020–21 (731 j) |
|---|---:|---:|
| TWIN | **51,32 %** | **56,32 %** |
| Vote causal majoritaire des trois grammaires | 47,30 % | 52,75 % |
| Vote nominal des trois troncs | 49,04 % | 53,42 % |
| Oracle : TWIN et troncs | 83,68 % | 77,16 % |
| Oracle : TWIN et grammaires | 90,67 % | 83,18 % |
| Oracle : TWIN, troncs et grammaires | 92,18 % | 84,56 % |

Deux troncs horaires identiques votent dans le témoin nominal : ni trois modèles de base indépendants ni comparaison statistique de trois votes indépendants. L'union oracle ne double-compte pas leurs corrections. Les trois grammaires apportent des corrections exclusives sans qu’une règle de choix fiable soit démontrée : le vote majoritaire cause davantage de dégâts qu'il ne répare (229/201 et 151/114). Ces candidats peuvent nourrir un menu diversifié mais ne valident pas 60 % en prédiction.

Rejeu : `python check.py BASE.py PRIX_VOLUME.py MIROIRS.py MINUTE_HEURE.py`, chemins des trois sources et hashes décrits au [protocole](PROTOCOL.md) et contrôlés dans le [code](check.py). [Agrégats](metrics.json), sans sortie par cas ni accès à la réserve.
