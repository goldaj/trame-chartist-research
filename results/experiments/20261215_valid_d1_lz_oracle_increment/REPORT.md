# VALID J+1 — Le menu approche 98 % avec les réponses, mais l’ordre des phrases ne bat pas le témoin

À partir du menu de 11 votes distincts (TWIN compris), j’ai ajouté le simple histogramme des états intrajournaliers, puis le vote LZ78. Les origines et la direction cible sont vérifiées identiques. L’oracle peut **voir la réponse vraie et basculer individuellement**, ce qui est impossible en prévision.

| Période | TWIN | Oracle natif | + Histogramme | + Phrases chronologiques | + Phrases inversées à la place |
|---|---:|---:|---:|---:|---:|
| 2018–19 (730 j) | 51,32 % | 87,99 % | 94,75 % (+49 cas) | 97,24 % (+18) | 96,13 % (+10) |
| 2020–21 (731 j) | 56,32 % | 86,96 % | 96,25 % (+62 cas) | 97,75 % (+10) | 97,45 % (+8) |

Les phrases couvrent quelques erreurs supplémentaires, mais **476/512** décalages témoins font au moins aussi bien en 2018–19 et **449/512** en 2020–21. Les décalages préservent les votes dans chaque bloc mois × sens de TWIN et servent uniquement de référence rétrospective. Le gain ne permet donc pas d’attribuer l’apport à la chronologie du découpage. Le menu natif comporte aussi des votes très asymétriques, comme [déjà documenté](../20261215_valid_d1_preq_oracle_menu/REPORT.md). La diversité peut donner un plafond proche de 100 % sans fournir de signal permettant de choisir le bon vote.

À retenir pour le sélecteur causal : un plafond élevé n’est plus le critère suffisant pour ajouter un expert ; tester son utilité au-delà d’un témoin de diversité. Pas de score de sélection 97 %, ni de confirmation de 60 %, ni de réserve ouverte. [Protocole avant mesure](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json), sources par empreinte dans le script.
