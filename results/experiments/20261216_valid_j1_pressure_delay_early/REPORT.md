# VALID — Le 60,35 % de la pression retardée ne se retrouve pas sur les années précédentes

| Précision directionnelle équilibrée | 2018 | 2019 | 2020 | 2021 |
|---|---:|---:|---:|---:|
| TWIN | 49,917 % | 52,500 % | 56,652 % | 55,698 % |
| Pression immédiat | 47,628 % | 52,700 % | 60,260 % | 51,417 % |
| Pression à retour retardé | 47,913 % | 51,935 % | 60,346 % | 52,780 % |
| Borne inférieure unilatérale 95 %, retardé | 44,408 % | 46,804 % | **56,509 %** | 48,730 % |

Le rejeu exact après gel perd face à TWIN les deux années antérieures (−2,005 et −0,565 points) et en 2021 (−2,917 points). Même sur 2020, le lot qui a déclenché le gel, la borne à 95 % par blocs mensuels reste nettement sous 60 %. Les Brier 2018 et 2019 sont aussi plus mauvais que TWIN. La variante est **gelée et non promue**, aucun entraînement/hyperparamètre retouché. Les années anciennes sont hors du premier essai mais ne constituent pas une réserve confirmatoire indépendante de TRAME.

Contrôles horaires et de mutation du futur réussis ; le code reçoit un argument historique ordinal inutilisé : `python check.py pression.py parent.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés, `PYTHONPATH=.` et CPU 1 fil. Parents vérifiés par empreinte, aucune donnée par cas, réserve fermée.