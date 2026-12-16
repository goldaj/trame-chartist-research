# H+1 — Le chemin entre les deux impulsions n’améliore pas CUT

| Précision équilibrée, en % | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 | 53,807 |
| Bilan, sans ordre | 55,863 | 53,451 |
| Intervalle réel | 55,658 | 54,045 |
| Rotation | 55,846 | 53,960 |
| Réordonnancement pair/impair | 55,892 | 53,166 |

8 760 heures admissibles chaque année, 26 279 origines initiales TRAIN avec les douze bougies requises. Vocabulaire de 24 états pour chaque variante d’ordre, contre 8 pour le bilan. Les témoins utilisent les mêmes corps et restent distincts : 2 471 et 2 450 tokens changent par rotation ; 5 190 et 4 897 en pair/impair. En pratique les témoins préservent les magnitudes ; les égalités sur le deuxième corps peuvent sélectionner une occurrence différente avec la règle « première position » (aucune prétention de conservation de l'identité de cette occurrence). Le bilan du modèle arrondit les sommes à 12 décimales pour distinguer le zéro des résidus numériques.

En 2021 l’intervalle donne +0,237 point contre CUT (IC par rééchantillonnage mensuel [-1,118 ; +1,844]), 797 corrections et 778 dégradations ; le Brier se dégrade (0,248392 contre 0,248220, plus petit = meilleur). En 2020 il perd 1,172 point contre CUT (IC [-1,698 ; -0,718]), 363 corrections et 466 dégradations. L’ordre ne bat même pas les deux témoins en 2020. Aucune promotion. Le score CUT global reste 55,714 % sur 43 800 origines, pas les chiffres locaux ci-dessus.

Données H1 figées SHA256 `ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546`. Décodeur à mémoire 30 jours hérité, apprentissage seulement sur étiquettes déjà closes, même coefficient et seuil pour tous. Les bougies d’entrée sont strictement antérieures à l’origine et aucun prix, score par cas ni données réservées ne sont publiés. Code : `python check.py /chemin/parent.py /chemin/loader.py` depuis la racine du jeu de données validé, CPU 1 fil ; parent [check.py](../20261216_h1_minute_halves_vote/check.py) blob `e7f10f315261c42d0c0324501eac38d6bacb5002`, chargeur figé blob `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Détails et intervalles](results.json).
