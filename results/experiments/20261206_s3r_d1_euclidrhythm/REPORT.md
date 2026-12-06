# D1-75 · EUCLIDRHYTHM

Premier test inspiré de la musique : traiter les plus grandes variations horaires comme des accents et chercher si elles tombent sur un rythme de **6 ou 9 pulsations par jour**. Sur les 1 826 jours, le candidat atteint **53,96 % contre 54,52 %** pour TWIN (−0,56 point ; IC apparié mensuel 95 % [−1,36 ; +0,21]). La grille irrégulière, au même nombre de pulsations, arrive à 53,93 % : rien n'isole un avantage de la régularité.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| Pulsations réparties régulièrement | 53,96 % | 0,247782 |
| Même motif déplacé d'une heure | 53,76 % | 0,247931 |
| Grille irrégulière, mêmes nombres de pulsations | 53,93 % | 0,247694 |

Déplacer la mesure change le taux de frappes à phase fixe sur **1 355 jours (74,2 %)** à six pulsations et **1 475 (80,8 %)** à neuf. Le meilleur alignement sur n'importe quel décalage reste exactement le même : le témoin transposé isole les champs d'ancrage et non tout le rythme. Le contrôle irrégulier porte, lui, sur l'ensemble de la grille. Les trois extensions ont un rang effectif de six en TRAIN. La fixture montre que le token distingue un motif de sa transposition à mêmes mouvements ; cela ne suffit pas pour la prévision. Il reste à séparer syncopes et rythmes superposés de ce test de pulsation.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_75_EUCLIDRHYTHM.md) · [Code](../../../research/s3r_d1/euclidrhythm.py) · [Agrégats](metrics.json). Tests de phase, silence, causalité et échelle passés; référence TWIN et double exécution reproduites exactement. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.euclidrhythm --out daily75`. Réserves intactes.
