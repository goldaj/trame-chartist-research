# D1-760 · COUNTERWEIGHT

**Les hiérarchies opposées de volume et de concentration ne battent pas TWIN.** Pour un triplet d’heures, le volume mesure combien s’est échangé et la somme des carrés des parts minute mesure si les échanges sont concentrés. La première hiérarchie doit être l’inverse strict de la seconde, avec un changement de signe entre la première et la dernière heure. La fixture montre le rôle du classement complet : si les deux heures extrêmes gardent leurs positions relatives mais que le rang central ne concorde pas, la coupe est refusée. Aucun token n’est recalculé après le constat.

Sur **1 826 jours** 2017–21 : **1 401** fermetures à la minute (76,73 %), après 10,64 h en moyenne. La condition de direction réduit la couverture par rapport au témoin simple (1 686 jours). TRAIN : 705 jours 2015–16, 1 433 jours 2013–16, avant embargo.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Concentration sur clôtures minute | 1401 | 53,715 % | 54,461 % |
| Concentration sur volumes agrégés 5 min | 1242 | 54,428 % | 54,308 % |
| Part des 15 premières minutes | 1615 | 52,724 % | 53,563 % |
| Même classement inverse, sans condition de direction | 1686 | 52,919 % | 52,995 % |

Le modèle principal change **66 décisions**, cède **0,059 point** à TWIN (IC mensuel apparié [−0,852 ; +0,782]). Son Brier est nominalement plus faible (0,247601 contre 0,247736) sans avantage directionnel établi. Toute fenêtre ouverte conserve TWIN. Réserve 2022–26 fermée, or non testé, aucun ordre, aucun prix ou résultat individuel publié.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/counterweight_d1_760.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/counterweight_d1_760.py <sortie>`.
