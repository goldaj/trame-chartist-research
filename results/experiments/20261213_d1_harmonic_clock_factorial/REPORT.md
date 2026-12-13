# J+1 · Les mêmes tokens à la lecture donnent 17 décisions différentes à cause de l’apprentissage

Sur **1 826 jours**, les horloges physique (P) et active (A) donnent les **mêmes champs dans chaque cas** ; 16 des 1 441 dates TRAIN diffèrent. On croise l’horloge du TRAIN avec celle de lecture en reproduisant les deux diagonales historiques.

| TRAIN | Lecture physique | Lecture active |
|---|---:|---:|
| Physique | 53,325 % | 53,325 % |
| Active | 53,300 % | 53,300 % |
| TWIN | **54,521 %** | **54,521 %** |

Par ligne, les probabilités sont **strictement identiques** entre les deux lectures. Changer seulement l’horloge de TRAIN à lecture fixe change 17 directions (8 réparations, 9 dommages, −0,026 point ; IC95 % apparié [−0,421 ; +0,355] point). Face à TWIN, la tête physique répare 59 erreurs et en crée 82 ; l’active 53 et 77. Aucune amélioration.

Ce test reproduit à J+1 le diagnostic factoriel de [H+1](../20261213_h1_harmonic_clock_factorial/REPORT.md), sur une autre cible mais sur des années de marché qui se recouvrent. On ne doit pas compter les deux diagonales comme deux confirmations du découpage à la lecture. Ne pas choisir l’horloge d’entraînement à la vue de cet écart minime.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Précontrôle UTC positif ; archives originales `a` et `b` rejouées avec mêmes diagnostics. Un fil CPU, aucune valeur de réserve ni fichier par cas publié. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python run.py <archive-originale-D1-887>`.
