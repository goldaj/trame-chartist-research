# D1-10 · LEDGER-D1

**Aucun des neuf cycles D1 ne bat COMPASS-D1 après correction pour les essais multiples**. Sur les mêmes 1 826 clôtures cibles 2017–21, les 61 vecteurs publiés en agrégat représentent 36 probabilités distinctes et seulement 31 suites de directions distinctes. Aucun cycle rejeté; aucun ajustement ni accès à la réserve.

| Repère | Précision équilibrée |
|---|---:|
| COMPASS-D1 | 53,52 % |
| Maximum brut, témoin de redistribution MASS | 53,98 % |
| Frugal MASS (hors témoins) | 53,77 % |
| Frugal PULSE-D1 | 53,72 % |

Le meilleur écart brut sur COMPASS-D1 est **+0,46 point** et concerne un témoin. Il faudrait dépasser **2,96 points** en analyse mensuelle et **3,12 points** en analyse trimestrielle pour que les deux bornes basses simultanées soient positives (en plus de quatre années favorables). Personne ne franchit ce double critère. L’enveloppe descriptive supérieure pour les méthodes déjà testées atteint 57,12 % par mois et 57,07 % par trimestre. Ce n’est ni une validation indépendante, ni un plafond des méthodes futures. Le meilleur Brier descriptif, 0,247432, appartient à CONTEXT et ne correspond pas à la meilleure direction.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_10_LEDGER_D1.md) : `bdf03012584ab025e405551dc3be9879fccf2a7f`. Les neuf archives ont les mêmes dates, cibles et seuils exacts. L’audit vérifie leurs empreintes; la relecture CPU monothread produit un JSON identique. [Agrégats, alias et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ledger_d1 --root . --out daily10` à partir des sorties privées des neuf cycles publiés. Aucun prix ou cas unitaire publié.

**Suite** : ne pas optimiser le score qui a gagné le classement. Tester une borne de variation découpée par chocs plutôt que d’autres interactions calendaires ou d’autres coefficients de redistribution; conserver COMPASS-D1 comme repère.
