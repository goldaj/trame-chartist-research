# Frontière minimale de couverture des transitions J+1

[Préenregistrement](PROTOCOL.md) 132313cb91b0a8f8abc83ecfc7eb66784f092539. 65 536 mots binaires exhaustifs : 60 344 ferment le jeu des quatre transitions (92,08 % synthétique, non fréquence marché), 5 192 ne le ferment pas en 16 signes ; minimalité, complément et permutation du masque vérifiés pour chaque mot. Longueur minimale 5, longueurs 5–16 possibles. Horloge et contenu de bord ne sont pas alias. Décodeur de table par classe, 4 pseudo-observations, fenêtres chronologiques. 42 évaluations, 6 × 7. Aucune réserve 2022–26.

| Fenêtre | Origines | Fermetures | Clé | BA % | Borne vs LAST pp | Borne vs CLOCK pp | Borne vs COUNT pp |
|---|---:|---:|---|---:|---:|---:|---:|
| 2015 | 365 | 325 | LAST | 44.059 | 0.000 | -10.777 | -10.358 |
| 2015 | 365 | 325 | CLOCK | 50.718 | 2.695 | 0.000 | 0.017 |
| 2015 | 365 | 325 | EDGE | 50.606 | 2.382 | -3.492 | -3.000 |
| 2015 | 365 | 325 | COUNT | 50.153 | 1.682 | -1.237 | 0.000 |
| 2015 | 365 | 325 | FIX8 | 52.718 | 1.637 | -4.594 | -3.945 |
| 2015 | 365 | 325 | LAG | 45.605 | -3.271 | -9.336 | -8.865 |
| 2015 | 365 | 325 | MASK | 51.929 | 3.828 | -1.143 | -0.726 |
| 2016 | 366 | 286 | LAST | 53.068 | 0.000 | -4.217 | -4.287 |
| 2016 | 366 | 286 | CLOCK | 53.553 | -3.879 | 0.000 | -2.130 |
| 2016 | 366 | 286 | EDGE | 52.738 | -4.822 | -3.634 | -3.517 |
| 2016 | 366 | 286 | COUNT | 53.654 | -3.558 | -1.822 | 0.000 |
| 2016 | 366 | 286 | FIX8 | 53.022 | -4.701 | -5.411 | -4.149 |
| 2016 | 366 | 286 | LAG | 52.573 | -7.125 | -6.732 | -6.250 |
| 2016 | 366 | 286 | MASK | 52.454 | -5.991 | -5.476 | -4.856 |
| 2017 | 365 | 313 | LAST | 46.597 | 0.000 | -6.811 | -10.013 |
| 2017 | 365 | 313 | CLOCK | 47.472 | -5.196 | 0.000 | -7.151 |
| 2017 | 365 | 313 | EDGE | 50.437 | -1.601 | -1.795 | -6.667 |
| 2017 | 365 | 313 | COUNT | 51.080 | -1.941 | -0.153 | 0.000 |
| 2017 | 365 | 313 | FIX8 | 52.268 | 0.483 | -2.682 | -4.978 |
| 2017 | 365 | 313 | LAG | 54.140 | 2.211 | 1.390 | -1.817 |
| 2017 | 365 | 313 | MASK | 47.827 | -1.088 | -3.832 | -7.774 |
| 2018 | 365 | 352 | LAST | 44.368 | 0.000 | -9.706 | -12.236 |
| 2018 | 365 | 352 | CLOCK | 50.294 | 2.449 | 0.000 | -3.724 |
| 2018 | 365 | 352 | EDGE | 49.434 | 0.427 | -4.574 | -6.605 |
| 2018 | 365 | 352 | COUNT | 50.721 | 1.081 | -2.982 | 0.000 |
| 2018 | 365 | 352 | FIX8 | 50.335 | 1.489 | -4.418 | -5.549 |
| 2018 | 365 | 352 | LAG | 48.027 | -0.500 | -5.481 | -8.476 |
| 2018 | 365 | 352 | MASK | 50.042 | 2.474 | -2.124 | -4.724 |
| 2019 | 365 | 320 | LAST | 51.005 | 0.000 | -8.038 | -5.984 |
| 2019 | 365 | 320 | CLOCK | 53.330 | -3.820 | 0.000 | -1.192 |
| 2019 | 365 | 320 | EDGE | 51.651 | -4.344 | -6.332 | -4.473 |
| 2019 | 365 | 320 | COUNT | 52.497 | -3.891 | -3.258 | 0.000 |
| 2019 | 365 | 320 | FIX8 | 58.254 | 1.923 | -0.902 | 0.912 |
| 2019 | 365 | 320 | LAG | 51.387 | -3.905 | -6.671 | -4.892 |
| 2019 | 365 | 320 | MASK | 50.292 | -2.135 | -8.487 | -6.558 |
| 2020–21 | 731 | 641 | LAST | 57.362 | 0.000 | 1.052 | 1.399 |
| 2020–21 | 731 | 641 | CLOCK | 53.342 | -7.483 | 0.000 | -0.983 |
| 2020–21 | 731 | 641 | EDGE | 50.394 | -10.740 | -5.412 | -5.277 |
| 2020–21 | 731 | 641 | COUNT | 52.895 | -7.932 | -1.857 | 0.000 |
| 2020–21 | 731 | 641 | FIX8 | 49.582 | -11.785 | -7.538 | -7.238 |
| 2020–21 | 731 | 641 | LAG | 51.350 | -9.914 | -5.490 | -4.924 |
| 2020–21 | 731 | 641 | MASK | 56.899 | -1.606 | 1.040 | 1.495 |

## Conclusion

L'horloge CLOCK est informative contre LAST faible en 2015 (50,718 vs 44,059, borne +2,695 pp) et 2018 (50,294 vs 44,368, +2,449) mais l'arête initiale EDGE ne surpasse pas l'horloge dans ces périodes. Le témoin fixe FIX8 atteint 58,254 % en 2019, sans borne positive contre CLOCK. En 2020/21, MASK 56,899 % dépasse CLOCK 53,342 % (borne +1,040) et COUNT 52,895 (+1,495), mais pas LAST 57,362 (borne −1,606). MASK distingue incomplétude et transitions absentes, pas un ordre complet. Les 641/731 clôtures réelles sont distinctes du taux synthétique. Aucun transport du gain ; ni preuve de 60 % ni promotion. TWIN gelé 56,317 % descriptif seulement, non comparé par origine. Une segmentation informative n'est pas nécessairement un signal directionnel.
