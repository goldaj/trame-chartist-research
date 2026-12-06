# Cycle 14 · ATLAS : dictionnaire de trajectoires sans labels

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/0b17cf087b3234339c8fe00a4e8fd61e375ad2e8/research/s3r_exotic/PROTOCOL_14_ATLAS.md). BTC/USD Bitstamp H1, 60 779 entraînement et 17 520 MONITOR. Prototypes ajustés sur 8 192 lignes TRAIN régulièrement espacées, sans cibles; leur distance et le décodage sont ensuite appliqués à tous les cas.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + UTC | 54,67 % | 0,247418 |
| Ancre + descripteurs continus | 54,00 % | 0,248012 |
| 8 prototypes durs / doux | 54,57 / 54,62 % | 0,247470 / 0,247421 |
| 32 prototypes durs / doux (doux primaire) | 54,56 / 54,62 % | 0,247459 / 0,247419 |
| 128 prototypes durs / doux | 54,61 / 54,66 % | 0,247401 / 0,247419 |

Le primaire récupère +0,62 pp vs ajout continu des mêmes descripteurs (IC apparié [0,14 ; 1,07]) mais reste sous l’ancre seule de 0,05 pp (IC [−0,07 ; −0,02]). Aucune promotion. La reconstruction MONITOR baisse de 0.268 à 0.102 par dimension, mais cela ne se traduit pas par un gain directionnel. Les trois dictionnaires représentent 96, 384, 1 536 scalaires de géométrie appris avant le Ridge ; bilan de remplissage et empreintes dans [metrics.json](metrics.json).

Deux exécutions identiques octet pour octet (métriques, prédictions et dictionnaires). `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.atlas --out exotic14` sous Python 3.12.16 / NumPy 2.3.5. Cas et dictionnaires appris hors Git, aucun jeu réservé ouvert.

**Suite** : tester une grammaire à **états de réaction** (le décodeur conditionne le signe d’une même forme à la volatilité/le contexte) plutôt que reconstruire la forme elle-même. La meilleure compression n’est pas automatiquement la meilleure prédiction.
