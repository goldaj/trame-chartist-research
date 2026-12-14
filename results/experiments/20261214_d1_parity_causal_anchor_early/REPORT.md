# J+1 · Déplacer la fenêtre change le résultat, sans battre TWIN

TRAIN 145 jours (un de moins après intersection des trois fenêtres), MONITOR 2020 de 365 jours, intersection 357. Origine et cible UTC fixes. TWIN : **56,832 %** sur toutes les dates et **57,229 %** sur les dates communes.

| Fenêtre reculée de | Histogramme sans parité | Parité |
|---|---:|---:|
| 0 h | 56,078 % | 51,943 % |
| 1 h | 52,376 % | 52,716 % |
| 2 h | 53,253 % | 55,998 % |

Le meilleur décalage observé pour la parité est 2 h, mais ne dépasse ni l’histogramme sans décalage ni TWIN. À 2 h, 44 réparations et 49 nuisances vs la référence, borne inférieure −3,815 points. L’ordre relatif des modèles change quand on remplace une ou deux observations aux extrémités, malgré la même période et les mêmes jours. Ne choisir aucune fenêtre à partir de ce classement. Réserve 2022–26 intacte.

Rejouer `python run.py RACINE_ARTEFACTS DOSSIER_ZIP_Q4 DOSSIER_REST`. Les fenêtres n’utilisent jamais de bougie plus récente que l’ancrage standard, excluent trois heures de maintenance et écartent toute fenêtre incomplète.
