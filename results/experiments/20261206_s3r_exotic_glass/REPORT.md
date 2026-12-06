# Cycle 71 · GLASS : les probabilités de CAIRN résistent-elles au découpage temporel ?

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/1a34f5d109d4d8c458c24ead422348d402413d16/research/s3r_exotic/PROTOCOL_71_GLASS.md). Aucun modèle réentraîné, aucune donnée de marché relue. Les quatre archives concordent sur leurs empreintes et sur les 43 800 origines, cibles et seuils des plis 2017–21.

| Variante | Brier (plus bas = mieux) | Précision directionnelle équilibrée |
|---|---:|---:|
| CUT | 0,245642 | 55,714 % |
| PIVOT | 0,245599 | 55,543 % |
| ARC-minute | 0,245511 | 55,515 % |
| CAIRN non pondéré | 0,245526 | 55,681 % |
| CAIRN original | 0,245478 | 55,680 % |
| CAIRN rééquilibré | **0,245461** | 55,704 % |

- **CAIRN original** réduit la perte de Brier face à CUT de 0,000164, soit environ 0,067 % de la perte de CUT, dans quatre années sur cinq. Les bornes unilatérales corrigées du gain restent positives par mois (+0,000055) et par trimestre (+0,000022). Il passe aussi contre les poids égaux et les volumes tournés, mais ces marges sont très faibles. Il ne se distingue ni de PIVOT ni d’ARC aux deux granularités.
- **CAIRN rééquilibré** gagne le classement ponctuel en Brier mais ne passe aucun des six comparatifs du protocole et ne bat CUT que trois années sur cinq. Une valeur moyenne légèrement meilleure n’est donc pas une raison de retenir le rééquilibrage.
- Le seuil directionnel n’a pas bougé : CAIRN original est à −0,035 point de CUT. Une baisse du Brier peut venir de probabilités moins éloignées du résultat sans produire davantage de décisions correctes. Cette réanalyse a été décidée après avoir vu les scores moyens sur les mêmes années : c’est un diagnostic rétrospectif, pas une validation indépendante ni une preuve de gain pour la direction.

Tests : identités d’origines et d’empreintes, refus des lignes permutées, écarts nuls et positifs sur fixtures de blocs inégaux; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, années, métriques](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.glass --out exotic71`

**Suite possible :** distinguer accumulation ponctuelle et retour au même niveau après excursion. Donner à chaque bande historique un champ de réentrée séparé du temps total passé et contrôler les comptes avec une permutation des visites. Tester la direction sans toucher aux seuils ni au corpus réservé.
