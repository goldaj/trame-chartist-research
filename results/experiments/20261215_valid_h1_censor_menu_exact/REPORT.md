# VALID · Trois variantes CENSOR couvrent presque les mêmes erreurs que cinq

Le [menu CENSOR](../20261206_s3r_exotic_censor/REPORT.md) contient des variantes de l'information disponible en fin d'heure. En choisissant seulement sur 26 279 origines 2017–19, **min15 + min5 + only_h1** conserve **95,75 %** (2020) et **96,99 %** (2021) de la masse d'erreurs CUT qu'un oracle connaissant chaque réponse pourrait corriger avec les cinq variantes. Les menus gelés coïncident ici avec le meilleur menu a posteriori à chaque taille ; c'est une stabilité de *couverture*, pas une capacité à localiser les corrections en temps réel.

| Nombre d'experts ajoutés à CUT | Plafond avec réponses 2020 | Plafond avec réponses 2021 | Vote 2020 | Vote 2021 |
|---|---:|---:|---:|---:|
| 0 | 56,82 % | 53,81 % | 56,82 % | 53,81 % |
| 1 | 70,79 % | 67,70 % | 54,10 % | 52,93 % |
| 2 | 74,23 % | 70,93 % | 56,80 % | 53,79 % |
| 3 | 76,08 % | 72,55 % | 55,15 % | 53,39 % |
| 5 | 76,93 % | 73,14 % | 55,66 % | 53,49 % |

Le vote est celui des experts ajoutés, avec repli CUT en cas d'égalité ; pour un expert il s'agit simplement de sa décision. Sur 8 760 puis 8 759 heures, même le menu complet laisse respectivement 2 023 et 2 352 erreurs CUT non réparables. Il n'y a pas de raison d'agrandir encore cette famille avant de tester une information indépendante capable de choisir l'expert à chaque origine. Les scores oracle ne sont ni des prévisions, ni une atteinte des 60 %. Les branches de censure partagent données et modèle ; elles ne sont pas cinq sources indépendantes.

Aucun expert doublon ou exactement inverse en TRAIN ; test de mutation des étiquettes MONITOR et fixtures d'union/déduplication passés. Rejeu `python check.py <archive CUT> <archive CENSOR>`. [Protocole](PROTOCOL.md) · [Métriques et menus de même taille](metrics.json).