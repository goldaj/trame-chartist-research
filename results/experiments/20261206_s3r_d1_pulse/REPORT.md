# D1-06 · PULSE-D1

**53,65 % de précision équilibrée**, contre 53,53 % avec des blocs de six heures. Aucune supériorité établie de l’horloge en variation absolue. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| PULSE-D1 | 53,65 % | 0,248137 |
| Blocs de six heures | 53,53 % | 0,248120 |
| Quarts PULSE triés | 53,39 % | 0,248112 |
| Frugal, dernier net et somme des produits | 53,72 % | 0,248126 |

PULSE – horloge : +0,12 point, IC mensuel apparié 95 % −0,57 à +0,81 point, 2/5 années gagnantes. PULSE – trié : +0,26 point (−0,30 à +0,86; 3/5). PULSE – COMPASS : +0,13 point (−0,42 à +0,68; 2/5). Le frugal a la meilleure estimation ponctuelle parmi ces variantes, pas une preuve de gain. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_06_PULSE_D1.md) : `dfcbbedce5e0ed1405936f9c028c25e74b477b1b`. Tests synthétiques : conservation du net, interpolation traversant plusieurs quarts, séance plate, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.pulse_d1 --data input --out daily06`. Aucun prix ou cas unitaire publié.

**Suite** : tester la concordance entre trajectoires de deux jours closes, par horizon intrajournalier homologue, avec un témoin où les ancrages horaires sont décalés et un contrôle de direction quotidienne seule.
