# GRAM : distribuer les coupes sans lire leur durée future

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions passées sur les 1 728 chemins synthétiques et suffixes alternatifs après émission.

| Règle | Âge 1 | Âge 2 | Âge 3 | Forcée à 4 |
|---|---:|---:|---:|---:|
| Seuil fixe | 25,00 % | 18,75 % | 14,06 % | 42,19 % |
| Seuil conditionné à l’âge | 25 % | 25 % | 25 % | 25 % |
| Âge seul : loi de durée appariée | 25 % | 25 % | 25 % | 25 % |
| Seuils gelés sous dérive prévue au protocole | 50,00 % | 33,33 % | 16,67 % | 0 % |

Les taux de coupure conditionnels à la survie 1/4, 1/3 et 1/2 produisent une loi uniforme sans connaître le futur. Mais un témoin d’âge seul tiré indépendamment parmi quatre durées uniformes serait déjà en désaccord **75 %** du temps avec une coupe de même distribution. Un cas extrême, le témoin de contenu par rotation de l'alphabet de six sur douze, conserve exactement l’histogramme et change la durée sur les 1 728 chemins : c'est un contre-exemple couplé, **pas** un témoin indépendant. L'assertion de causalité compare tous les suffixes possibles après émission.

Une coupe équilibrée peut disparaître sous dérive sans aucun changement du code. Prochain filtre avant toute prévision : mesurer par année, à paramètres gelés, le taux de censure, la distribution conditionnelle par âge et la divergence de contenu relativement à un témoin qui échantillonne des durées de TRAIN sans regarder les durées TEST. Si l’âge seul explique la différence, ne pas promouvoir. Aucun fit ni score BTC, réserve fermée.
