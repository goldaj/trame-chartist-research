# D1-27 · HOURGLASS : la redistribution du volume ne dépasse pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/d6d33e7206aa217dbfd6224449b6b688093f3583/research/s3r_d1/PROTOCOL_27_HOURGLASS.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/hourglass.py). 1 826 clôtures cibles 2017–21 ; même décodeur, mêmes jours, réserves intactes.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| hourglass | 54.37 % | 0.24774 |
| lean | 54.33 % | 0.24774 |
| reverse | 54.08 % | 0.24778 |
| uniform | 54.23 % | 0.24776 |

**54,37 % contre 54,52 %** pour TWIN additif (−0,15 point ; IC apparié mensuel 95 % −0,90 à +0,65 point). Le profil réel dépasse légèrement l'uniforme (54,23 %) et l'inversé (54,08 %), mais les deux contrastes recouvrent zéro, et seuls deux plis battent TWIN. Aucun critère principal rempli. Le Brier est quasiment inchangé. Le volume total relatif compte déjà parmi les entrées de TWIN ; ce test n'ajoute pas de preuve utile sur le déplacement horaire du volume.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures d'identité, de déplacement maximal, d'échelle, de causalité et de volumes invalides. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.hourglass --data input --out daily27`. Aucun prix ou vecteur par date publié.
