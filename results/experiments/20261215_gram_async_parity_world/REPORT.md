# GRAM · Les mêmes signes reçus peuvent justifier deux prévisions opposées

Dans une fixture où deux sources alternent à des rythmes opposés, utiliser leurs dernières valeurs **avec leurs âges séparés** donne **57,68 %** pour le produit de leurs signes au pas *suivant*. Aligner les deux sources à la dernière date commune, puis corriger la phase, donne **55,46 %**. Chaque source seule vaut 50 %. Il ne s'agit pas de cours réels : on connaît ici la loi synthétique qui rend l'information utile.

| Contrôle sur 36 864 combinaisons mot–âges pondérées | Exactitude |
|---|---:|
| A seul ou B seul | 50,00 % |
| Dernières valeurs, âges oubliés | 47,02 % |
| Côté inverse systématique du même produit | 52,98 % |
| Correction avec âges intervertis entre sources | 51,16 % |
| Dernier instant commun avec correction de phase | 55,46 % |
| Dernières valeurs propres + âges correctement attachés | **57,68 %** |

Exemple : les deux derniers signes reçus valent +. Si B a été lu à l'origine, la meilleure prévision est −; s'il date d'un pas, c'est +. Le produit seul ne sait pas les distinguer. En notant a et b les âges observés, l'espérance du produit futur est `dernier_A × dernier_B × (3/5)^(a+1) × (−3/5)^(b+1)`. Le signe de cette espérance est la meilleure décision avec ces préfixes; sa magnitude règle la confiance. Le calcul exact vérifie cette identité pour les neuf couples d'âges, sans jamais observer un signe postérieur à l'origine. Synchroniser en jetant l'observation la plus fraîche a un coût mesurable dans cette fixture, mais l'horloge n'ajoute pas en soi du signal sur les marchés : il faudrait identifier une dépendance stable et mesurer les dates de réception.

[Protocole](PROTOCOL.md) fixé avant exécution au commit `aeaef31fc47248b0911113592cba938b2227352d`. Rejeu `python check.py`, [comptes](metrics.json), [code](check.py). Aucun score BTC ni réserve.