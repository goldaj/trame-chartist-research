# Cycle 22 · SUTURE : états cumulatifs et contrôle lissé

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d8077cf8ae0dcd5431c1e117f51fab00ebc49a68/research/s3r_exotic/PROTOCOL_22_SUTURE.md). Même BTC H1 : 60 779 entraînement, 17 520 MONITOR. Échelle des déplacements actualisée après chaque émission, accumulateurs remis à zéro après franchissement ou lacune. Origines avec échauffement valide : 60779 TRAIN et 17520 MONITOR ; aucune exclusion.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre ORBIT + heure UTC | **54,72 %** | 0,247450 |
| SUTURE seul petit seuil, avec ancre | 54,62 % | 0,247527 |
| SUTURE trois seuils, primaire | 54,45 % | 0,247455 |
| Lissages sans seuil, avec ancre | 54,58 % | **0,247384** |
| SUTURE avec états/âges déphasés dans TRAIN | 54,54 % | 0,247493 |

Primaire : −0,27 pp vs ancre (IC apparié mensuel [−0,57 ; +0,02]), −0,13 pp vs lissage (IC [−0,38 ; +0,11]). Aucun gain directionnel ; davantage de seuils ne fait pas mieux que le seul petit seuil. Pas de promotion. Un léger écart de Brier n’établit pas de gain sur la cible.

Tests sur accumulation, chauffe, remise à zéro après lacune et futur. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.suture --out exotic22` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : tester l’association locale entre changements de prix et volume minute sur les seules bougies déjà closes ; écarter toute interprétation comme flux acheteur/vendeur observé sans données d’agresseur.
