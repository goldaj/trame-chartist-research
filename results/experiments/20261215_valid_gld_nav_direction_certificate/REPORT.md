# VALID : les divergences GLD/NAV ne se limitent pas aux mouvements minuscules

Deux marques déjà observées et mêmes dates. La décomposition de la variation du différentiel entre cours de clôture et NAV est vérifiée sur chaque paire. Cette différence est un **diagnostic rétrospectif** : aucun modèle, aucun seuil appliqué à une prévision, et aucun décompte attribué causalement à la seule heure de publication.

| Période | Séances consécutives | Signes strictement opposés | Encore opposés avec bande 5 pb | Certifiés par somme / variation du différentiel |
|---|---:|---:|---:|---:|
| 2005–14 | 2 516 | 723 (28,74 %) | 593 (23,57 %) | 974 / 1 365 |
| 2015–19 | 1 258 | 357 (28,38 %) | 288 (22,89 %) | 537 / 714 |
| 2020–21 | 505 | 137 (27,13 %) | 108 (21,39 %) | 208 / 283 |

La bande reclasse aussi des petits mouvements en « plat » ; elle ne retranche aucune séance. La règle sur la variation du différentiel certifie 643 accords supplémentaires par rapport à la somme des deux écarts absolus, sans aucune opposition certifiée. La divergence de signe reste fréquente même en écartant les quasi-zéros de l'opposition stricte. Ne pas traiter la cible NAV comme la cible de clôture, ni l’ajustement de la prochaine séance comme information disponible au départ. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-labels-GLD/check.py> <archive-sponsor> <clôtures-GLD-pré2022>`.