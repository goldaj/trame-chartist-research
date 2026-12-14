# GRAM · La confirmation forte rend les vétos invisibles
Protocole préalable 8068c102ec5463dc41aa889fad87fbf2d3d21bad. 65 536 chemins symboliques exhaustifs (quatre paires de rendements). Les 714 clôtures identiques du transfert D1 ne suffisaient pas à expliquer pourquoi ; ici on tient les règles de véto fixes et change le type de confirmation.

| Confirmation | Local émet | Plat émet | Rangs différents |
|---|---:|---:|---:|
| Même signe positif, tout | 39 615 | 38 159 | 1 754 (2,68 %) |
| Au moins un choc positif fort | 36 975 | 36 975 | 0 |
| Deux hausses faibles | 6 734 | 4 340 | 2 404 (3,67 %) |

Démonstration du cas fort : sur toute barre de confirmation, aucun actif n’a de baisse et au moins un arme instantanément. Le premier instant de confirmation est donc exactement le premier instant satisfaisant le filtre, indépendamment du passé et du véto. Contre-exemple faible : `(-2,+2),(+1,+1),(-2,-2),(-2,-2)` ; le méta-état local survit à la première barre et clôt à la seconde, le plat ne clôt pas. Cela ne prouve pas quelle variante de confirmation dominait vraiment le test marché. En pratique vérifier d’abord, sur TRAIN uniquement, si la confirmation explique à elle seule la frontière et si les désaccords subsistent à activation/latence égales. Aucun score, aucune donnée de marché et aucune réserve.
