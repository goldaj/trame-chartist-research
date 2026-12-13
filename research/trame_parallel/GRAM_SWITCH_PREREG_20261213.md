# GRAM — Avant d’apprendre quand changer de grammaire

Les [prévisions hors sous-pli 2013–16](../../results/experiments/20261213_valid_pre2017_twin_oof/REPORT.md) sont effectivement disponibles, et le [concurrent de trois signes](../../results/experiments/20261213_d1_sign_word_oof/REPORT.md) apporte 683 désaccords internes. La prochaine question est qui choisir, pas quelle nouvelle combinaison de ratios calculer.

## Porte minimale à tester en premier

- **Population** : désaccords entre l’additif de TWIN et le dictionnaire ordonné, mêmes origines et cibles. Les interactions historiques sont un témoin d’opportunité, pas un candidat d’arbitrage à 8 états (63 désaccords). Ne jamais entraîner sur les 1 826 jours de référence comme s’il s’agissait de TRAIN.
- **Orientations séparées** : TWIN hausse→non-hausse et TWIN non-hausse→hausse. Par orientation, rapporter un avantage sur les cas inversés qui tient compte de l’exactitude équilibrée. Un témoin signaux bruts n’a que sens, marge de TWIN et calendrier. Le bras expérimental ajoute une lecture prédictive du régime, réduite d’abord à **deux états par orientation**, avec support minimal fixé avant la lecture des résultats ; pas dix variantes de seuil.
- **Test causal** : reconstruire dans chaque sous-pli les événements d’arbitrage déjà résolus avec embargo. La dernière période interne à vérifier est séparée des mois de calibration avant toute observation ; ne pas ajuster de seuil après avoir vu sa performance. S’il n’y a pas assez de désaccords par état, fusionner selon la règle préenregistrée ou rester au repère. Comparer à un quota de modifications de même ordre appris sur TRAIN, pas à un budget choisi après observation du score.

## Fixture de juste évaluation

Si la cohorte contient 60 % de hausses et si une porte hausse→non-hausse est juste dans 45 % de ses modifications, elle améliore pourtant la précision équilibrée : une correction de non-hausse vaut 1/(2×0,40 N), et une hausse dégradée 1/(2×0,60 N). Avec 20 modifications dont 9 correctes et 11 dégradées, le gain est 2,083 / N, soit +0,208 point pour N=1 000. Dans la direction inverse, avec les mêmes 9/11, les poids s’inversent et le gain devient **−0,625 point**. Ainsi « moins de la moitié » n’est pas à lui seul un rejet et « même nombre de choix » ne garantit pas des bras comparables. Sur données réelles : poids finaux de la cohorte pour l’évaluation ; jamais de fréquences de classes futures pour choisir ou entraîner.

Conserver le modèle direct, la porte de confiance et le témoin sans ordre. Publier les réparations/dégradations par orientation, score équilibré et Brier, puis immobiliser le candidat si le signal tient hors de ces sous-plis. **Document de conception seulement**, aucun arbitre testé sur BTC ici. [Recherche de référence](GRAM_PREDICTIVE_STATES_20261213.md).
