# VALID · Un choix rétrospectif des heures donne 60 % même sur le placebo

En 2020, si l’on choisit **après avoir vu les réponses** les cellules (heure de la semaine et côté CUT) dans lesquelles un expert opposé aurait gagné, on obtient **60,59 %**. La même sélection sur des réponses permutées dans les désaccords donne **60,31 %** en médiane (quantiles 5–95 % : 60,03–60,60 %). Les permutations préservent les performances CUT et le nombre de corrections accessibles, à mois UTC et côté CUT constants; elles ne conservent pas toute la dépendance temporelle. Les 60 % ne mesurent ici ni information prédictive ni preuve statistique, et le témoin n'est pas un verdict sur la prédictibilité du marché.

| H+1 | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Heure de la semaine, cellules gelées sur TRAIN | 56,434 % | 53,019 % |
| Heure du jour, cellules gelées sur TRAIN | 56,273 % | 53,973 % |
| Heure de la semaine choisie après les réponses | 60,591 % | 57,909 % |
| Même sélection rétrospective, placebo médian | 60,310 % | 57,904 % |

Le vrai sélecteur causal par semaine dégrade CUT en 2021 : 544 réparations, 613 dommages, IC hebdomadaire −1,563 à −0,014 pp. L'heure du jour ne donne pas de gain répliqué et l’IC de 2021 inclut zéro. La conséquence n'est pas d'empêcher l'arbitre de changer chaque heure : c'est de **geler les règles avant de lire les réponses** puis confirmer sur un lot indépendant, sans remettre le calendrier en concurrence après coup.

[Protocole](PROTOCOL.md) gelé au commit `bc6c66f4cfa4cf54244a3fd7b503f4c78adc7dae`. 26 280 origines TRAIN avant 2020; 114 cellules hebdomadaires et 6 quotidiennes retenues par la règle. Mutation des cibles MONITOR sans effet sur ces choix. Rejouer `python check.py <prédictions-CENSOR-épinglées.npz>`; [scores agrégés](metrics.json), [code](check.py). Réserve fermée.