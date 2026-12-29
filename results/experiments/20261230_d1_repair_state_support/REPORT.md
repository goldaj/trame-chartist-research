# J+1 — le support TRAIN ne distingue pas les dissidences utiles

**Hypothèse réfutée pour la fenêtre 2020–21 et ce menu.** [Préenregistrement](PREREG.md) (`0efcb5983a38132099e2d668ebc8dcd5a0553f55`) · [Code](run.js) · [Agrégats](metrics.json). Les 270/270 BA du routage parent et les six partitions de capacité complètes sont reproduites. 26 825 fixtures, 116 préfixes, 504 contrôles causaux des routeurs parents, 12 égalités de seuil zéro et 48 inclusions des seuils. Deux exécutions identiques (7,605 et 6,736 s). Aucun accès après 2021.

Même aux deux seuils les plus exigeants préenregistrés (100 observations TRAIN au total ou au moins 50 dans chacune des classes), **les 315/315 erreurs de LAST ajusté présentent encore une tête dissidente admissible**, dont les 295 réparations qui exigeaient une minorité du menu initial. La capacité oracle reste 100 %. Mais il suffit aussi d'une tête admissible pour endommager **413/416 des bonnes décisions (99,28 %), contre 414/416 avant filtre**. Une seule exposition disparaît (classe 0). En classe 0, au seuil 50 par classe, 125/125 erreurs réparables contre 205/208 bonnes décisions exposées (98,56 %) ; en classe 1, 190/190 contre 208/208. Le test ne démontre ni stabilité temporelle d'un état ni force de son association à la cible ; il montre que le problème ne se réduit pas aux cellules presque vides.

## Toutes les fenêtres et tous les seuils

Les deux fractions sont dans l'ordre des classes 0 et 1. Le nombre de réparations minoritaires est défini relativement au **menu parent fixe**, pas à une majorité recalculée après filtrage. `both` exige le seuil dans chacune des deux classes ; `total` somme les deux.

| Fenêtre | Support | Seuil | Réparables / erreurs | Minoritaires | Exposés / bons LAST | Oracle BA % |
|---|---|---:|---|---|---|---:|
| 2015 | total | 0 | 101/102 ; 99/102 | 82/99 | 74/75 ; 85/86 | 98,920 |
| 2015 | total | 5 | 101/102 ; 97/102 | 82/97 | 74/75 ; 85/86 | 98,388 |
| 2015 | total | 20 | 101/102 ; 96/102 | 82/96 | 74/75 ; 85/86 | 98,122 |
| 2015 | total | 50 | 95/102 ; 75/102 | 76/75 | 65/75 ; 80/86 | 90,842 |
| 2015 | total | 100 | 78/102 ; 16/102 | 59/16 | 20/75 ; 67/86 | 70,348 |
| 2015 | both | 0 | 101/102 ; 99/102 | 82/99 | 74/75 ; 85/86 | 98,920 |
| 2015 | both | 5 | 101/102 ; 96/102 | 82/96 | 74/75 ; 85/86 | 98,122 |
| 2015 | both | 10 | 101/102 ; 92/102 | 82/92 | 73/75 ; 85/86 | 97,058 |
| 2015 | both | 20 | 99/102 ; 75/102 | 80/75 | 65/75 ; 83/86 | 91,972 |
| 2015 | both | 50 | 78/102 ; 0/102 | 59/0 | 0/75 ; 67/86 | 66,093 |
| 2016 | total | 0 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | total | 5 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | total | 20 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | total | 50 | 95/95 ; 90/95 | 95/90 | 55/61 ; 114/115 | 98,810 |
| 2016 | total | 100 | 75/95 ; 67/95 | 75/67 | 42/61 ; 93/115 | 86,923 |
| 2016 | both | 0 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | both | 5 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | both | 10 | 95/95 ; 92/95 | 95/92 | 57/61 ; 114/115 | 99,286 |
| 2016 | both | 20 | 95/95 ; 91/95 | 95/91 | 55/61 ; 114/115 | 99,048 |
| 2016 | both | 50 | 75/95 ; 65/95 | 75/65 | 38/61 ; 93/115 | 86,447 |
| 2017 | total | 0 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | total | 5 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | total | 20 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | total | 50 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | total | 100 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | both | 0 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | both | 5 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | both | 10 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | both | 20 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2017 | both | 50 | 82/82 ; 82/82 | 56/52 | 66/66 ; 135/135 | 100,000 |
| 2018 | total | 0 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | total | 5 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | total | 20 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | total | 50 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | total | 100 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | both | 0 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | both | 5 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | both | 10 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | both | 20 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2018 | both | 50 | 84/84 ; 78/78 | 69/75 | 102/102 ; 101/101 | 100,000 |
| 2019 | total | 0 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | total | 5 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | total | 20 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | total | 50 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | total | 100 | 93/93 ; 92/93 | 40/73 | 83/84 ; 95/95 | 99,734 |
| 2019 | both | 0 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | both | 5 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | both | 10 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | both | 20 | 93/93 ; 92/93 | 40/73 | 84/84 ; 95/95 | 99,734 |
| 2019 | both | 50 | 93/93 ; 92/93 | 40/73 | 83/84 ; 95/95 | 99,734 |
| 2020–21 | total | 0 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | total | 5 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | total | 20 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | total | 50 | 125/125 ; 190/190 | 109/186 | 205/208 ; 208/208 | 100,000 |
| 2020–21 | total | 100 | 125/125 ; 190/190 | 109/186 | 205/208 ; 208/208 | 100,000 |
| 2020–21 | both | 0 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | both | 5 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | both | 10 | 125/125 ; 190/190 | 109/186 | 206/208 ; 208/208 | 100,000 |
| 2020–21 | both | 20 | 125/125 ; 190/190 | 109/186 | 205/208 ; 208/208 | 100,000 |
| 2020–21 | both | 50 | 125/125 ; 190/190 | 109/186 | 205/208 ; 208/208 | 100,000 |

En 2015, both50 ramène l'oracle à 66,093 %, avec zéro réparation de classe 1 ; en 2016, both50 à 86,447 %. Les TRAIN anciens sont moins longs : ne pas comparer naïvement les seuils absolus entre époques. En 2017–18, toutes les capacités et expositions restent exactement identiques à seuil 0 ; en 2019, une exposition est éliminée sans perdre de réparation. La présence d'un état fréquent ne fournit donc pas un critère suffisamment sélectif parmi ces têtes. Aucun seuil n'est sélectionné.

**Conclusion pratique :** augmenter le support minimal ne suffit pas à franchir le plafond dans le menu actuel. Une prochaine piste doit apporter une information disponible avant la cible qui distingue les erreurs à corriger des décisions déjà correctes, plutôt que compter uniquement la fréquence d'un état ou élargir le menu. L'oracle utilise les réponses après coup et n'est pas une stratégie prédictive. Les 270 replays servent exclusivement à vérifier ce diagnostic ; aucun nouveau lot/score ajouté au compteur. Réserve fermée.
