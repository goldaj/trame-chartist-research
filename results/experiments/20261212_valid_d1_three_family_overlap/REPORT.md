# D1 : même un arbitre parfait entre ces trois correcteurs plafonnerait à 57,78 %

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Intersections agrégées](metrics.json). Rejeu exact des trois bras, mêmes 1 826 dates, probabilités et seuil TWIN, mêmes labels. Aucun nouvel ajustement de décodeur ni de règle. Comparaison déterministe des décisions (pas un test indépendant).

| Correcteur gelé | Réparations | Nouvelles erreurs | Précision équilibrée |
|---|---:|---:|---:|
| Grandes amplitudes TRAIN | 50 | 70 | 53,461 % |
| Accord d’époques | 2 | 9 | 54,105 % |
| Excursions héritées | 14 | 30 | 53,639 % |
| Bascule si l’un des trois la propose | 59 | 91 | 52,792 % |
| Bascule si au moins deux la proposent | — | — | 53,953 % |

La somme brute est 66 réparations ; l’union n’en a que **59** (31 non-hausses et 28 hausses). Les deux réparations du verrou d’époques étaient déjà présentes dans le bras amplitude. Les excursions y ajoutent neuf réparations inédites. Un oracle, inaccessible et exempt de nouvelles erreurs, monterait de **54,521 % à 57,783 %**, pas à 60 %. Il faudrait encore au minimum **38 réparations nettes inédites** dans la classe la plus pondérée, même en supposant qu’on réalise déjà cet oracle. L’intersection n’est pas nulle, mais l’obstacle le plus immédiat est la rareté des nouvelles erreurs réparables et la coexistence de 91 dégradations potentielles. Ajouter un arbitre sur le même petit pool ne peut changer ce plafond sans produire de nouvelles décisions.

Pour reproduire, copier les `check.py` des trois pilotes amplitude, époques et excursions en `amp.py`, `era.py`, `lane.py` à côté du programme (SHA contrôlées) ; puis un fil CPU, depuis la racine des données qualifiées. Aucune sortie individuelle publiée. Ce n’est pas un plafond pour toutes les grammaires, ni une recommandation de portefeuille, ni une ouverture de réserve.
