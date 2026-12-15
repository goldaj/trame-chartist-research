# H1 · Les analogues par voisinage ne sauvent pas le mot ordonné

Le mot conserve l’ordre de six blocs de quatre bougies ; son témoin trie les six mêmes valeurs. Les représentations diffèrent pour **8 467/8 759** heures en 2020 et **8 520/8 759** en 2021. Contrôle de troncature réussi. Même CUT, même historique, mêmes seuils.

| Décodeur | Représentation | 2020 | 2021 |
| --- | --- | ---: | ---: |
| CUT | référence | 56,825 % | 53,813 % |
| Ridge | résumé seul | 56,570 % | 53,652 % |
| Ridge | blocs ordonnés | 56,187 % | 53,368 % |
| Ridge | blocs triés | 56,664 % | 53,618 % |
| 64 voisins | résumé seul | 56,004 % | 53,160 % |
| 64 voisins | blocs ordonnés | 55,374 % | 53,597 % |
| 64 voisins | blocs triés | 56,437 % | 53,233 % |

En 2020 les analogues ordonnés font moins bien que les triés (**−1,062 point**, IC95 [−2,047 ; −0,109]) ; le sens s’inverse en 2021 (+0,364 [−0,704 ; +1,427]) sans avantage établi. Le modèle ordonné à voisins change **1 109** puis **1 056** décisions par rapport à CUT (493/616 et 519/537 réparations/dégradations) : un modèle qui bouge davantage ne corrige pas nécessairement mieux. Aucun bras ne dépasse CUT.

Rejouer au checkout TRAME avec `PYTHONPATH=. python check.py <squelette graphe H1 épinglé>` sur un fil CPU. Pas de validation indépendante ni de données individuelles, réserve intacte.