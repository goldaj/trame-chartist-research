# Adapter la densité du régime sans nouveaux labels J+1

Protocole préalable [e176f50](https://github.com/goldaj/trame-chartist-research/commit/e176f50353e9ce013770c58875bc928cb257542d). 48 ajustements/rejeux, six fenêtres, contextes signe/magnitude/volume, densité récente sur 90 origines jusqu'à t, weights non appris à partir de TEST labels. Tous bras ont même support 485 jours. 2 rejeux identiques, fixture annulation algébrique du poids en probabilité conditionnelle et support des fenêtres PASS. 

| Fenêtre | TRAIN | TEST | Bras | BA % | Borne basse Δ LAST pp | Changements |
|---|---:|---:|---|---:|---:|---:|
| 2015–2015 | 610 | 365 | LAST | 44.059 | 0.000 | 0 |
| 2015–2015 | 610 | 365 | FULL | 50.374 | 0.631 | 179 |
| 2015–2015 | 610 | 365 | LAST-RATIO4 | 44.059 | 0.000 | 0 |
| 2015–2015 | 610 | 365 | LAST-RATIO8 | 44.059 | 0.000 | 0 |
| 2015–2015 | 610 | 365 | LAST-RATIO8-PRIOR | 44.059 | 0.000 | 0 |
| 2015–2015 | 610 | 365 | FULL-RATIO8 | 50.374 | 0.631 | 179 |
| 2015–2015 | 610 | 365 | LAST-RATIO8-LAG365 | 44.059 | 0.000 | 0 |
| 2015–2015 | 610 | 365 | LAST-RATIO8-FROZEN | 44.059 | 0.000 | 0 |
| 2016–2016 | 975 | 366 | LAST | 53.068 | 0.000 | 0 |
| 2016–2016 | 975 | 366 | FULL | 51.529 | -5.376 | 120 |
| 2016–2016 | 975 | 366 | LAST-RATIO4 | 53.068 | 0.000 | 0 |
| 2016–2016 | 975 | 366 | LAST-RATIO8 | 53.068 | 0.000 | 0 |
| 2016–2016 | 975 | 366 | LAST-RATIO8-PRIOR | 53.068 | 0.000 | 0 |
| 2016–2016 | 975 | 366 | FULL-RATIO8 | 51.529 | -5.376 | 120 |
| 2016–2016 | 975 | 366 | LAST-RATIO8-LAG365 | 52.399 | -2.047 | 23 |
| 2016–2016 | 975 | 366 | LAST-RATIO8-FROZEN | 53.068 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | LAST | 46.597 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | FULL | 45.526 | -6.646 | 120 |
| 2017–2017 | 1341 | 365 | LAST-RATIO4 | 46.597 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | LAST-RATIO8 | 46.597 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | LAST-RATIO8-PRIOR | 46.597 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | FULL-RATIO8 | 45.526 | -6.646 | 120 |
| 2017–2017 | 1341 | 365 | LAST-RATIO8-LAG365 | 46.597 | 0.000 | 0 |
| 2017–2017 | 1341 | 365 | LAST-RATIO8-FROZEN | 46.597 | 0.000 | 0 |
| 2018–2018 | 1706 | 365 | LAST | 55.632 | 0.000 | 0 |
| 2018–2018 | 1706 | 365 | FULL | 50.719 | -8.492 | 130 |
| 2018–2018 | 1706 | 365 | LAST-RATIO4 | 55.632 | 0.000 | 0 |
| 2018–2018 | 1706 | 365 | LAST-RATIO8 | 55.632 | 0.000 | 0 |
| 2018–2018 | 1706 | 365 | LAST-RATIO8-PRIOR | 55.632 | 0.000 | 0 |
| 2018–2018 | 1706 | 365 | FULL-RATIO8 | 50.719 | -8.492 | 130 |
| 2018–2018 | 1706 | 365 | LAST-RATIO8-LAG365 | 55.415 | -0.812 | 11 |
| 2018–2018 | 1706 | 365 | LAST-RATIO8-FROZEN | 55.632 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | LAST | 51.005 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | FULL | 49.231 | -4.533 | 82 |
| 2019–2019 | 2071 | 365 | LAST-RATIO4 | 51.005 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | LAST-RATIO8 | 51.005 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | LAST-RATIO8-PRIOR | 51.005 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | FULL-RATIO8 | 49.231 | -4.533 | 82 |
| 2019–2019 | 2071 | 365 | LAST-RATIO8-LAG365 | 51.005 | 0.000 | 0 |
| 2019–2019 | 2071 | 365 | LAST-RATIO8-FROZEN | 51.005 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | LAST | 57.362 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | FULL | 55.665 | -4.806 | 176 |
| 2020–2021 | 2436 | 731 | LAST-RATIO4 | 57.362 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | LAST-RATIO8 | 57.362 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | LAST-RATIO8-PRIOR | 57.362 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | FULL-RATIO8 | 55.665 | -4.806 | 176 |
| 2020–2021 | 2436 | 731 | LAST-RATIO8-LAG365 | 57.362 | 0.000 | 0 |
| 2020–2021 | 2436 | 731 | LAST-RATIO8-FROZEN | 57.362 | 0.000 | 0 |

2020/21 : **tous les cinq bras LAST repondérés reproduisent exactement LAST 57,362 %**, malgré une diminution de taille effective moyenne de2436 à2232 pour ratio8 (minimum1815). FULL55,665 % (176 bascules, borne−4,806). FULL-RATIO8 et FULL sont identiques par construction : le même facteur multiplie les comptes des deux labels dans chaque cellule, donc s'annule dans la probabilité conditionnelle. Rien ne se gagne en repondérant chaque cellule du même poids sans changer les liens conditionnels. Sur les six fenêtres, LAST-RATIO4, LAST-RATIO8, LAST-RATIO8-PRIOR et FROZEN ne changent aucune décision ; seul LAG365 change 23 cas en 2016 et 11 en 2018, tous deux négatifs en BA. Cette correction de distribution sans labels n'arrive pas à détecter une nouvelle orientation utile. Elle suppose une conditionnelle suffisamment stable ; le test n'établit pas cette hypothèse sur le marché. Ne pas retuner les fenêtres ou les ratios. Le support plus long réduit TRAIN ; ne pas comparer sans appariement à d'autres lots.

Aucune promotion, TWIN non apparié, réserve fermée. Reproduction Node.js `node runner.js <CSV borné>`. Aucune prévision individuelle ni poids publiés.
