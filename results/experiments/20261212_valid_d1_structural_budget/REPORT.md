# D1 : huit dates ne peuvent pas suffire, mais 124 ne sont pas impossibles par simple décompte

[Protocole](PROTOCOL.md) · [Calcul et tests](check.js) (`node check.js`). Agrégats uniquement : TWIN 54,5206 %, 843 non-hausses et 983 hausses. Il manque 5,4794 points pour 60 %. Un correcteur qui laisse TWIN intact ailleurs gagne au plus la masse équilibrée des dates qu’il touche, et moins si certaines étaient déjà correctes. Chaque correction vaut 1/(2 × effectif de sa classe).

| Périmètre possible de correction | Dates | Masse possible selon le mélange des classes | Maximum optimiste de BA, si toutes les dates réparent une erreur |
|---|---:|---:|---:|
| Horloge/nombre des fermetures | 8 | 0,407–0,474 point | 54,995 % |
| Identité des paires | 124 | 6,307–7,355 points | 61,875 % |

Il faudrait au minimum **93 corrections nettes** si toutes bénéficient de la pondération la plus favorable et **108** si toutes tombent dans la classe majoritaire. Il s’agit d’une condition optimiste avec zéro dégradation et aucun contrôle de confiance, pas du nombre de dates qu’un modèle saura corriger.

Le seuil de 10 % du pilote de tickets est un choix de méthode, non une condition mathématique de l’objectif. Il reste intact : **pas de fit** sur le pilote ; le décompte distingue seulement l’impossibilité du sous-canal horaire d’une couverture d’identité insuffisante pour le protocole. N’appliquer ces bornes qu’à un correcteur local qui garde TWIN à l’identique ailleurs : un nouveau modèle entraîné sur tout le lot pourrait changer d’autres dates. Si la recherche avance vers l’identité, il faut un nouveau mécanisme qualifié et un budget réalisé en TRAIN, pas choisir un seuil à partir de MONITOR. Aucune réserve ni label par cas lu.
