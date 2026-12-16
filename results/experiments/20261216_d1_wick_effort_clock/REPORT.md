# J+1 · Les mèches pondérées ne battent pas TWIN

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Position de clôture pondérée par volume en deux demi-journées | 54,625 % | 53,772 % |
| Même découpage sans volume | 53,394 % | 54,963 % |
| Même nombre d’heures, alternées | 52,018 % | 50,536 % |
| Volumes déplacés de six heures | **57,337 %** | 55,671 % |

Le volume vrai modifie le token sur 200 et 191 jours par rapport aux mêmes mèches non pondérées. Il ne rend pas les corrections plus fiables : 38 réparations pour 48 erreurs créées en 2020, 33 pour 40 en 2021. Le volume déplacé est descriptivement meilleur sur les deux lots, sans gain robuste face à TWIN. Brier du bras réel 0,241912 contre 0,243257 en 2020, mais 0,253207 contre 0,249911 en 2021, donc pas de gain répliqué. Le token repose sur une pression approximée à partir des bougies : il ne mesure pas le flux d’ordres acheteurs.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py` avec contrôles d’horloge et d’invariance de niveau. Réserve fermée.
