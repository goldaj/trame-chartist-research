# Capacité oracle par régime de volume actif (J+1)

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/f57cf5f164312ce9730d19195ac98f0748e48273) : diagnostic de plafond, pas une prévision. 224/224 BA du panel précédent reproduites exactement, 16 SHA, 30 720 fixtures de partition (réparations par classe et BA totale additives), deux reprises exactes 7,597 et 7,621 s ; SHA-256 JSON canonique bb4cf28e8819fedadc6b26370fd8bb7647f29085d7fb3b6bb3abff8d649c7c29. 40 groupes×fenêtres, quatre masques (160 plafonds) et 31 décalages circulaires par groupe (1 240 témoins), diagnostics non prédictifs séparés du compteur des 224 replays. Aucun nouvel estimateur, aucune donnée 2022–2026 lue.

La BA plafonnée vaut BA(LAST) + ½(R0/N0 + R1/N1), où R0/R1 sont les erreurs de LAST réparables par au moins une tête du groupe sur le masque. Les réparations sont connues en regardant la vraie réponse, donc une telle sélection est irréalisable au moment de la décision. Les plafonds actif et inactif conservent le même dénominateur sur toute la fenêtre ; les deux gains s'additionnent exactement. Le rang de volume quotidien >=7 est un proxy, pas des minutes actives H1.

| Actif / fenêtre | Groupe | BA LAST | Plafond tous jours | Plafond actif seul | Plafond inactif seul | R0/R1 actifs | R0/R1 inactifs | Décalages >= actif |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | ALL | 51,005 | 81,736 | 63,704 | 69,038 | 12/35 | 29/37 | 25/31 |
| BTC 2019–2019 | BASE | 51,005 | 51,005 | 51,005 | 51,005 | 0/0 | 0/0 | 31/31 |
| BTC 2019–2019 | BASIC | 51,005 | 66,046 | 56,407 | 60,644 | 5/15 | 20/15 | 27/31 |
| BTC 2019–2019 | PARENTS | 51,005 | 77,747 | 61,310 | 67,442 | 12/26 | 29/31 | 28/31 |
| BTC 2019–2019 | VOLUME | 51,005 | 60,677 | 54,811 | 56,871 | 5/9 | 17/4 | 23/31 |
| BTC 2020–2021 | ALL | 57,362 | 84,734 | 70,437 | 71,659 | 26/73 | 40/66 | 9/31 |
| BTC 2020–2021 | BASE | 57,362 | 57,362 | 57,362 | 57,362 | 0/0 | 0/0 | 31/31 |
| BTC 2020–2021 | BASIC | 57,362 | 71,252 | 63,306 | 65,307 | 17/27 | 32/25 | 24/31 |
| BTC 2020–2021 | PARENTS | 57,362 | 79,206 | 66,793 | 69,775 | 26/44 | 40/51 | 26/31 |
| BTC 2020–2021 | VOLUME | 57,362 | 67,459 | 61,949 | 62,871 | 18/15 | 30/8 | 17/31 |
| ETH 2019–2019 | ALL | 56,510 | 86,401 | 69,374 | 73,537 | 25/22 | 30/32 | 23/31 |
| ETH 2019–2019 | BASE | 56,510 | 56,510 | 56,510 | 56,510 | 0/0 | 0/0 | 31/31 |
| ETH 2019–2019 | BASIC | 56,510 | 74,086 | 63,339 | 67,257 | 14/11 | 17/22 | 25/31 |
| ETH 2019–2019 | PARENTS | 56,510 | 74,086 | 63,339 | 67,257 | 14/11 | 17/22 | 25/31 |
| ETH 2019–2019 | VOLUME | 56,510 | 70,697 | 63,074 | 64,132 | 13/11 | 17/11 | 13/31 |
| ETH 2020–2021 | ALL | 55,271 | 85,311 | 68,039 | 72,543 | 39/55 | 49/79 | 28/31 |
| ETH 2020–2021 | BASE | 55,271 | 55,271 | 55,271 | 55,271 | 0/0 | 0/0 | 31/31 |
| ETH 2020–2021 | BASIC | 55,271 | 71,908 | 62,428 | 64,750 | 25/27 | 28/42 | 25/31 |
| ETH 2020–2021 | PARENTS | 55,271 | 72,529 | 62,677 | 65,123 | 25/29 | 28/45 | 27/31 |
| ETH 2020–2021 | VOLUME | 55,271 | 71,258 | 62,525 | 64,004 | 24/29 | 28/36 | 19/31 |
| XRP 2019–2019 | ALL | 58,100 | 88,341 | 71,350 | 75,090 | 23/25 | 33/29 | 31/31 |
| XRP 2019–2019 | BASE | 58,100 | 58,100 | 58,100 | 58,100 | 0/0 | 0/0 | 31/31 |
| XRP 2019–2019 | BASIC | 58,100 | 73,982 | 64,887 | 67,195 | 15/10 | 24/10 | 24/31 |
| XRP 2019–2019 | PARENTS | 58,100 | 82,753 | 67,526 | 73,326 | 23/12 | 33/23 | 31/31 |
| XRP 2019–2019 | VOLUME | 58,100 | 74,276 | 64,887 | 67,489 | 15/10 | 24/11 | 26/31 |
| XRP 2020–2021 | ALL | 56,684 | 84,606 | 70,198 | 71,092 | 28/73 | 44/62 | 16/31 |
| XRP 2020–2021 | BASE | 56,684 | 56,684 | 56,684 | 56,684 | 0/0 | 0/0 | 31/31 |
| XRP 2020–2021 | BASIC | 56,684 | 70,256 | 62,836 | 64,103 | 21/24 | 36/17 | 21/31 |
| XRP 2020–2021 | PARENTS | 56,684 | 76,445 | 65,664 | 67,465 | 28/38 | 44/34 | 25/31 |
| XRP 2020–2021 | VOLUME | 56,684 | 71,421 | 63,484 | 64,622 | 21/29 | 36/21 | 21/31 |
| LTC 2019–2019 | ALL | 53,709 | 87,477 | 65,788 | 75,398 | 19/25 | 34/45 | 31/31 |
| LTC 2019–2019 | BASE | 53,709 | 53,709 | 53,709 | 53,709 | 0/0 | 0/0 | 31/31 |
| LTC 2019–2019 | BASIC | 53,709 | 71,224 | 60,015 | 64,917 | 11/12 | 24/17 | 30/31 |
| LTC 2019–2019 | PARENTS | 53,709 | 83,311 | 65,511 | 71,509 | 19/24 | 34/31 | 26/31 |
| LTC 2019–2019 | VOLUME | 53,709 | 77,057 | 59,737 | 71,029 | 11/11 | 24/39 | 31/31 |
| LTC 2020–2021 | ALL | 53,245 | 85,543 | 64,132 | 74,657 | 34/46 | 53/106 | 31/31 |
| LTC 2020–2021 | BASE | 53,245 | 53,245 | 53,245 | 53,245 | 0/0 | 0/0 | 31/31 |
| LTC 2020–2021 | BASIC | 53,245 | 67,046 | 58,476 | 61,815 | 20/18 | 35/27 | 31/31 |
| LTC 2020–2021 | PARENTS | 53,245 | 79,844 | 64,132 | 68,958 | 34/46 | 53/62 | 30/31 |
| LTC 2020–2021 | VOLUME | 53,245 | 75,724 | 58,735 | 70,235 | 20/20 | 35/92 | 31/31 |

## Interprétation et décision

- BTC 2020–21 : 331/731 jours actifs. PARENTS peut théoriquement corriger 161 erreurs (26+44 actifs, 40+51 inactifs) ; ALL 205 (26+73, 40+66), plafond 84,734 %. Les neuf têtes supplémentaires rendent donc **44 erreurs de classe 1 réparables**, aucune de classe 0. En 2019, même asymétrie : 15 erreurs de classe 1 nouvellement réparables, aucune de classe 0. Ce n'est pas un gain prédictif ; c'est un diagnostic d'asymétrie de l'ensemble et un objectif pour chercher des têtes à réparations complémentaires de classe 0. Il reste 59 et 51 erreurs irréparables par cette famille sur BTC récent.
- VOLUME seul : plafond tous jours 67,459 %, actif seulement 61,949 %, inactif seulement 62,871 %. En 2019, 60,677 % tous jours mais 54,811 % avec corrections actives seules et 56,871 % inactives seules. Ne pas surinterpréter un oracle qui dépasse 60 % : il ne détecte pas les bonnes têtes.
- Sur les huit fenêtres, ALL a un plafond inactif supérieur au plafond actif, en partie parce que le masque inactif contient plus d'origines. Sur BTC récent, 9/31 masques décalés ont une masse de réparations au moins égale au masque courant ; le retard préfixe 7 jours est supérieur (73,121 %). Sur 2019, 25/31 décalages égalent ou dépassent. Aucun argument pour concentrer un routeur sur cette mesure d'activité quotidienne.
- Le résultat historique H1 concernant les minutes effectivement actives n'est donc ni confirmé ni infirmé par ce proxy J1. Rechercher une source indépendante de réparations de classe 0, et comparer sur même support et mêmes origines, pas choisir les têtes d'après ces erreurs observées. Aucune promotion, aucun score de prévision à 60 % confirmé.

Détails des effectifs, erreurs non réparables et contrôles décalés dans [metrics.json](metrics.json).

### Contrôle complémentaire : concentration des réparations parmi les erreurs de chaque classe

Les plafonds précédents pondèrent les réparations par le nombre total de cas de chaque classe dans la fenêtre. Une autre question est la proportion d'erreurs de LAST réparables *dans chaque régime*, moyenne non pondérée des deux proportions par classe. Vérifiée directement à partir des agrégats du même JSON (pas de nouvelle exécution ou sélection).

| BTC | Régime | R0 / erreurs0 | R1 / erreurs1 | Moyenne des deux taux |
|---|---|---:|---:|---:|
| 2019 | Actif | 12/32 | 35/45 | 57,64 % |
| 2019 | Inactif | 29/52 | 37/50 | 64,88 % |
| 2019 | Retard 7 j | 19/42 | 43/45 | 70,40 % |
| 2020–21 | Actif | 26/54 | 73/91 | 64,18 % |
| 2020–21 | Inactif | 40/71 | 66/99 | 61,50 % |
| 2020–21 | Retard 7 j | 33/63 | 86/86 | 76,19 % |

Le proxy actif présente donc une concentration conditionnelle légèrement supérieure à l'inactif sur la fenêtre récente, malgré une contribution à la BA globale plus basse (70,437 % contre 71,659 % avec repli LAST). Elle ne se transporte pas en 2019, demeure inférieure au témoin retardé dans les deux fenêtres et ne bénéficie pas à la classe non-haussière : 48,15 % contre 56,34 % récemment, 37,50 % contre 55,77 % en 2019. Conserver les deux dénominateurs et classer ce constat comme diagnostic oracle, non capacité de routage causal validée. Pas de nouveau score prédictif ni changement du verdict.
