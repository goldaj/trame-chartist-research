# Parseur streaming de course monotone H+1

7 fits, 14 évaluations, 8 742 origines TRAIN 2018, deux fenêtres DEV de 1 446 heures chacune. Trois segments continus isolés, seize empreintes source vérifiées, 256 fixtures et 2 048 tests de préfixe. Deux replays identiques octet pour octet, SHA-256 des métriques locales `edab33b8609efef535735a2908f5fa7d2ab5d225fa913b15367528122a44d5fd`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Bras | BA août-sept. | BA nov.-déc. | flips vs LAST | borne vs LAST (points) |
|---|---:|---:|---:|---:|
| LAST | 54,976 | 56,922 | 0/0 | 0,000/0,000 |
| RACE | 54,188 | 56,984 | 55/49 | -1,582/-0,836 |
| OPEN-AGE | 54,241 | 56,744 | 40/39 | -1,462/-0,876 |
| FIX4 | 54,976 | 56,922 | 0/0 | 0,000/0,000 |
| LAG-RACE | 54,923 | 56,856 | 7/7 | -0,396/-0,412 |
| CLOSED-SIGN | 54,976 | 56,922 | 0/0 | 0,000/0,000 |
| CLOSED-REASON | 54,909 | 56,479 | 32/36 | -0,633/-1,098 |

La course émet 306 fragments dans chaque fenêtre contre 361 pour FIX4 ; le retard en compte 305 puis 306. Les états RACE et FIX4 divergent sur 1 184 puis 1 206 heures ; les états RACE et retard diffèrent à chaque heure parce que l'âge courant s'incrémente ou retombe à zéro (différence syntaxique attendue, pas preuve de valeur prédictive). FIX4 et CLOSED-SIGN reproduisent exactement LAST sur les 2 892 heures. RACE baisse à 54,188 % contre LAST54,976 dans la première fenêtre (22 réparations,33 dégradations) puis 56,984 vs56,922 dans la seconde (25R/24H), bornes −1,582 et −0,836 point. Aucune valeur transportée ; CLOSED-SIGN améliore NLL dans la seconde mais aucune décision directionnelle.

Limites : couverture et durées des fragments différentes du fixe, le retard conserve quasi même fréquence mais origine déplacée. Pas de CUT apparié, données Bitstamp recherche non commerciale, aucune réception d'époque attestée, DEV réutilisés. Ne pas retuner, aucune promotion. Aucun prix brut, poids ou résultat individuel publié. Réserve fermée.
