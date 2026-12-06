# Cycle 10 · MINUTE-WORD : géométrie des minutes clôturées

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/390b4e05db37438e16f267106c0b9eaced87820b/research/s3r_exotic/PROTOCOL_10_MINUTE.md). BTC/USD Bitstamp, horizon cible toujours H1. Les 60 minutes présentes et la concordance au close H1 à 1 bp près ont été établies pour **60 779/60 779** origines TRAIN et **17 520/17 520** MONITOR. Toutes sont conservées. Aucune minute de l’heure cible n’est une entrée.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| M1 seul | 50,38 % | 0,249652 |
| ORBIT + M1 chronologique (primaire) | 54,38 % | 0,247446 |
| ORBIT + mêmes blocs triés par amplitude | 54,37 % | 0,247562 |
| ORBIT répété, 29 colonnes | 54,22 % | 0,247750 |

Le primaire gagne +0,10 pp vs ORBIT-4 (IC apparié mensuel [−0,18 ; +0,38] pp) ; le contraste contre le contrôle sans ordre est +0,006 pp (IC [−0,10 ; +0,11]). Ce découpage intra-heure ne démontre ni gain clair ni valeur directionnelle de l’ordre des bandes. Le test porte sur l'ajout d'information M1 à H1, pas une comparaison iso-information. Aucune promotion.

Les dix archives M1 ont été contrôlées par les tailles et empreintes Git du [manifeste](../../../research/data/reference/bitstamp_source_manifest.json), puis analysées en lecture locale. Tests : frontière de l’heure, discordance et minute manquante, mise à l'échelle de prix et volume. Deux exécutions identiques octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.minute_word --out exotic10` avec archives épinglées sous `input/`, Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : tester des références de régime plus longues et des horloges de session observables, sans changer l’horizon H1 ni laisser un régime futur décider de l’éligibilité.
