# Qualification absolue : le seuil de 60 % exige une marge

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), commit préalable `e21aff247b6bd5a94531e326b02e07d72f0330de`. Aucun fit ni prédiction supplémentaire. Deux replays exacts. Contrôle de la queue binomiale par inversion, 4 cas tous succès (forme fermée) et 43 rappels possibles sur les tailles 1/2/10/30 ; parité exacte des huit BA COUNT et Unanimité reconstruites depuis les agrégats de partition.

## Borne absolue, scénario IID illustratif seulement

| Actif | DEV | Rappels par classe (%) | BA (%) | Borne inférieure CP-Bonferroni (%) |
|---|---|---|---:|---:|
| BTC | 2019 | 53,672 / 50,532 | 52,102 | 44,598 |
| BTC | 2020–21 | 64,264 / 56,784 | 60,524 | 55,307 |
| ETH | 2019 | 55,026 / 56,818 | 55,922 | 48,396 |
| ETH | 2020–21 | 55,015 / 58,209 | 56,612 | 51,340 |
| XRP | 2019 | 60,000 / 55,882 | 57,941 | 50,418 |
| XRP | 2020–21 | 60,870 / 51,813 | 56,342 | 51,101 |
| LTC | 2019 | 63,784 / 45,000 | 54,392 | 47,001 |
| LTC | 2020–21 | 60,580 / 42,746 | 51,663 | 46,480 |

BTC 2020–21 : COUNT 224/333 et 202/398 réponses correctes par classe ; Unanimité 214/333 et 226/398, 440/731 brutes. BA 60,524 %, mais la borne absolue illustrée vaut 55,307 % sous hypothèse **IID conditionnelle non vérifiée** ; à ne pas confondre avec la borne par blocs de la différence Unanimité−COUNT (−0,163 pp). Chaque rappel utilise la borne exacte binomiale unilatérale à 97,5 %, la moyenne constitue une borne conservatrice conjointe par union de deux événements sous le modèle IID. Ces chiffres ne corrigent pas le choix exploratoire du candidat et ne remplacent pas une borne par blocs sur indépendant intact.

## Ordre de grandeur du budget

Approximation normale unilatérale indépendante, classe répartie comme dans le lot et rappels supposés **constants**, variance V/N de l'estimateur BA. Pour ce point BTC : V=0,238713 et marge 0,524 point au-dessus de 60 %. Il faudrait environ **23 514 origines indépendantes** pour une borne normale attendue au seuil, **53 732** pour une puissance de 80 %. Ce calcul normal simplifié n'est pas le budget pour la borne conservatrice CP-Bonferroni ni une prédiction d'années nécessaires ; la dépendance temporelle, le changement de régime, et la recherche multiple rendent une telle extrapolation fragile.

| BA hypothétique stable (classes équilibrées) | N attendu pour borne normale ≥60 % | N pour puissance 80 % |
|---:|---:|---:|
| 61,000 | 6437 | 14709 |
| 62,000 | 1594 | 3642 |
| 65,000 | 247 | 563 |
| 70,000 | 57 | 130 |

Le vrai objectif doit donc être un effet significativement au-dessus du seuil, pas une optimisation jusqu'à 60,01 % sur le même lot. Des points abondants mais fortement dépendants (petites bougies) ne sont pas automatiquement des observations indépendantes. Les résultats 2019 et multi-actifs n'établissent pas la stationnarité. Pas d'ouverture de la réserve, pas de réajustement, ni de nouvelle simulation marché.
