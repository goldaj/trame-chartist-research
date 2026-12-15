# VALID · Vérifier un score : la dépendance temporelle change surtout H+1

Le [calcul théorique sous indépendance](../20261211_valid_prospective_sample_floor/REPORT.md) comptait environ 3 687 origines pour avoir 80 % de chances de confirmer le seuil de 60 % si le vrai score est 62 %. On a maintenant un ordre de grandeur de la dépendance, estimé sur les **erreurs historiques de CUT et TWIN**, pas sur un futur candidat.

| Facteur de variance vs indépendance | H+1, 43 656 heures | J+1, 1 820 jours |
|---|---:|---:|
| Blocs de 1 jour, années mélangées | 0,96× | 1,00× |
| Blocs de 7 jours, années mélangées | 1,14× | 0,94× |
| Blocs de 28 jours, années mélangées | **1,99×** | 1,01× |
| Blocs de 28 jours, composition des années conservée | 1,19× | 0,93× |

À H+1, dans ce scénario illustratif à 62 %, les blocs de 28 jours donnent environ **184 à 306 jours** d'observation selon que l'on fixe ou non la composition par année, au lieu de **154 jours** dans le scénario indépendant. À J+1, les repères donnent environ **10,1 à 10,2 ans** dans cette illustration. Une variance faible sur cinq années ne garantit pas des erreurs indépendantes à l'avenir ; ne pas raccourcir la collecte quand le facteur estimé tombe sous 1. Les 65 blocs de 28 jours ne couvrent que les régimes déjà connus et les facteurs changeraient avec un candidat différent. Ces durées sont des ordres de grandeur avec le facteur des repères, **pas** un calendrier ni une nouvelle estimation de puissance garantie.

Même support pour les trois tailles : 364 premiers jours d'origine par an, sans interpolation. Variance de précision équilibrée séparée par classe et 4 096 tirages de blocs avec reclassement du dénominateur à chaque tirage. Taille de bloc à choisir avant le test final, jamais selon le résultat favorable. [Protocole](PROTOCOL.md) · [Calcul](check.py) · [Métriques](metrics.json). Aucune ouverture de la réserve.