# H+1 · L’amplitude des 24 dernières heures aide le token exact

| Exactitude conjointe, signe CUT et quartile d’amplitude | 2020, 8 736 h | 2021, 8 760 h |
|---|---:|---:|
| Fréquences globales figées | 15,018 % | 9,167 % |
| Fréquences globales mises à jour | 16,152 % | 15,240 % |
| Heure UTC, compteur mis à jour | 14,812 % | 13,699 % |
| Contexte médiane 24 h, figé **ou** mis à jour | **19,609 %** | **19,658 %** |

Par rapport aux fréquences globales également mises à jour, la médiane 24 h apporte **302 et 387 tokens justes** aux deux lots. Intervalles descriptifs à 95 % par mois : **+1,10 à +5,97** et **+0,62 à +8,76** points de token exact. Le quartile d’amplitude seul est correctement prédit à 34,81 % et 36,16 %. La log-perte d’amplitude baisse de 1,38234→1,31912 et de 1,38805→1,33986 par rapport au compteur global mis à jour.

L’effet provient du **contexte** de l’échelle récente et non du réentraînement du compteur : sur ces lots, le compteur à contexte mis à jour ne change **aucune** classe choisie par rapport à celui figé, malgré une petite amélioration probabiliste. Aucun des deux ne choisit le deuxième quartile : tester le mode par classe avant d’interpréter son alphabet comme complet. Direction CUT inchangée à **56,826 %/53,807 %** sur ce support. Résultat exploratoire, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_loader.py`.
