# D1-105 · LATCH

**Garder en mémoire le côté de la dernière excursion ne bat pas TWIN.** Sur 1 826 clôtures, 53,23 % contre 54,52 %, soit −1,29 point (IC apparié mensuel 95 % [−2,83 ; +0,26]), devant TWIN une année sur cinq.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN gelé, reconstruit | 54,52 % | 0,247736 |
| LATCH, mémoire dans la bande centrale | 53,23 % | 0,248181 |
| Revenir immédiatement à zéro | 53,27 % | 0,247781 |
| Même mémoire, retours tournés | 53,68 % | 0,248029 |

225 décisions changent (12,31 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même en corrigeant toutes ces décisions. Deux chemins au même prix final ont bien des états opposés dans la fixture. La mesure utilise la journée entièrement close et ne doit pas être interprétée comme disponible pendant la journée. Fixtures d'échelle, prix plat et avenir ; TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_105_LATCH.md) · [Code](../../../research/s3r_d1/latch.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.latch --out daily105`. Reconstituer auparavant TWIN D1-38.
