# GRAM — la mémoire entre clauses change les frontières suivantes, pas la première

Les deux parseurs ont le même budget maximal de huit symboles. Après fermeture d'une clause, l’un garde ces symboles et l’autre retire ceux déjà absorbés dans le token précédent. À durée égale (8 192 mots de 48 symboles par loi) :

| Loi synthétique | Mémoire conservée | Reset | Frontières communes | Paires consécutives à ≤2 événements (conserve/reset) |
|---|---:|---:|---:|---:|
| Tirages indépendants | 5 089 | 4 845 | 4 824 | 45 / 0 |
| Persistance | 4 205 | 3 822 | 3 811 | 0 / 0 |
| Persistance puis alternance cyclique | 2 500 | 2 278 | 2 274 | 0 / 0 |

La mémoire ne change **jamais** le premier déclenchement dans ces mots. Elle augmente de 5,0 à 10,0 % les frontières totales. Dans les sept événements après le changement de loi prédéfini, le nombre passe de **666 à 746**, sans que cela prouve un meilleur repérage de régime : même le corpus sans structure gagne 244 frontières nettes. À garder comme **ablation**, pas comme signal. Dans le corpus changement, la deuxième moitié suit le cycle des trois symboles ; les deux autres corpus ont la même fenêtre comparée sans vraie rupture. Les courtes rafales IID n’augmentent donc pas le nombre de observations indépendantes.

Préfixes testés sans suffixe, permutation de labels et conservation des comptages passés. La divergence de frontières sur un marché devra être appariée au même budget d’événements : comparer uniquement les comptes favorise la mémoire qui émet plus. `python surprise_retained_memory.py`. Pas de prix ni de score directionnel.
