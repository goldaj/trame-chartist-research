# Garde de faisabilité stationnaire des régimes cachés — H+1
Protocole bbc43855ddca948ce26f62c71377c12d5c5a81b6, erratum mécanique avant score d9ff2a6ed144a21e4121c92f3b6f341a0ab23ade. 24 fixtures de moments, 8749 TRAIN, deux DEV 1453 heures, 4 bras / 8 évaluations. Pas d'EM ni choix d'initialisation. La première tentative s'est arrêtée sur le type numérique du tableau LAST avant toute mesure.
 
**Résultat structurel : les covariances empiriques de signe aux retards 1, 2 et 3 sont (-,-,-) dans TRAIN 2018.** Dans les deux fenêtres DEV elles sont (-,-,+). Ainsi le retard 2 est négatif dans les trois échantillons, alors qu'il est non négatif pour tout HMM stationnaire à deux états et émissions Bernoulli conditionnellement indépendantes, quel que soit le signe du deuxième eigenvalue. Cela interdit l'appariement exact de ces moments empiriques par MOM2 : garde prévue déclenchée et fallback LAST. Cela ne démontre pas la négativité de la covariance de population ni l'impossibilité d'un HMM non stationnaire ; aucun intervalle d'incertitude sur ces signes dans ce lot. MOM1 est faisable car il ne cherche à reproduire que le retard 1, mais ne résout pas la contrainte de retard 2.
 
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | NLL août–sept. | NLL nov.–déc. |
|---|---:|---:|---:|---:|---:|
| LAST | 54.907 % | 57.060 % | 0/0 | 0.6886583 | 0.6832966 |
| IID | 50.000 % | 50.000 % | 750/733 | 0.6931472 | 0.6931472 |
| MOM1 | 54.907 % | 57.060 % | 0/0 | 0.6886732 | 0.6833048 |
| MOM2 | 54.907 % | 57.060 % | 0/0 | 0.6886583 | 0.6832966 |

**Conclusion.** MOM1, véritable filtre alternant calibré au moment 1, reproduit exactement les 2906 décisions LAST ; NLL légèrement plus mauvaise. MOM2 est un vrai fallback, pas un modèle HMM validé. Ce diagnostic fait le lien entre l'échec des HMM et une restriction structurale des modèles considérés, sans prouver que cette restriction explique à elle seule les résultats EM. Une architecture à plus d'états ou explicitement à mémoire observée serait distincte ; ne pas retuner les deux variantes. Aucun 60 % confirmé.
 
Agrégats dans metrics.json. Ni paramètres ajustés ni moments numériques de marché publiés. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs SHA-256 épinglés. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés ; CUT non apparié, réserve fermée.
