# VALID · Un oracle plus haut peut signaler des votes périmés, pas de meilleures prévisions

Sur MONITOR 2019–21, avec le même menu et la possibilité de choisir à chaque origine :

| Fraîcheur des votes experts | Oracle H+1 | Routeur H+1 | Oracle J+1 | Routeur J+1 |
|---|---:|---:|---:|---:|
| Courants | 89,222 % | 53,883 % | 88,211 % | 52,526 % |
| Une période plus vieux | 93,182 % | 53,377 % | 91,088 % | 49,176 % |
| Deux périodes plus vieux | **93,720 %** | **52,768 %** | **91,148 %** | **51,164 %** |

Références : **55,964 % H+1**, **55,062 % J+1**. Retarder de deux périodes crée 1 932 erreurs H+1 théoriquement réparables en plus et en perd 770 ; J+1 104/72. Ce sont des directions anciennes qui diffèrent davantage de la référence courante. Le témoin « suivre l’ancienne référence » tombe à 50,817 % et 49,017 %. Il ne s’agit pas de simulations d’une latence d’exécution réelle : les votes réutilisés visaient d’autres clôtures. L’oracle ne sait pas anticiper, il choisit simplement après avoir vu les réponses. Aucun routeur retenu, aucune réserve ouverte. `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON`.
