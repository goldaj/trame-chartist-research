# D1 — CFNAI : contenu publié ou simple calendrier ?

## Hypothèse et règle figées
Le signe du CFNAI mensuel tel qu'annoncé initialement pourrait aider à corriger TWIN pendant sept jours après publication. Règle volontairement sans ajustement : une valeur strictement positive indique la hausse, une négative la baisse. Cette hypothèse procyclique fixe n'implique pas que le score est prévisible ni qu'elle est optimale. Pas de règle inverse sélectionnée après lecture des résultats.

Vingt et une éditions originales seulement, selon [2017–18](../20261213_world_cfnai_vintages_2017_2018/REPORT.md), [2019/2021](../20261213_world_cfnai_vintages_outside_2020/REPORT.md) et [2020](../20261213_world_cfnai_live_vintage_chain/REPORT.md). Ne jamais remplir les trous. Activation au premier minuit UTC strictement après la date annoncée, pendant sept origines successives ; jamais sur le mois de référence. Cohorte de cible UTC, TWIN gelé et seuil prior strict, 1 826 jours jusqu'au 31 décembre 2021 maximum, réserve fermée.

## Contrôles et décision
- Cohorte complète TWIN, avec retour exact à TWIN hors fenêtre. Rapporter aussi les corrections et dégradations pondérées par classe, le nombre de jours et d'éditions, les deux plages 2017–19 / 2020–21 et une borne avec correction parfaite.
- Sur les seules fenêtres où deux éditions vérifiées sont espacées de 21–45 jours calendaires, comparer signe de l'édition nouvelle et signe périmé de l'édition précédente. Même masque, décisions identiques hors masque. Décompter combien de fenêtres changent réellement de signe ; ne pas assimiler sept répétitions à sept annonces indépendantes.
- Pas de Brier : sortie déterministe de signe, sans prétention de probabilité comparable. Pas de test confirmatoire ni d'optimisation en dessous de ce niveau de couverture ; une hausse hypothétique ne suffit pas. Deux lectures d'un gel, aucun prix ou cas publié, calcul CPU léger.
