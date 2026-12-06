# D1-17 · TWIN-CHECK

**54,52 % de précision équilibrée**, rejeu exact de l’additif TWIN. Il dépasse ses rangs décalés de deux jours sur cinq années, sans gain établi face à COMPASS-D1 ni à la transformation continue. Même 1 826 clôtures cibles 2017–21, cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Prix seul | 53,14 % | 0,247766 |
| Volume seul | 53,70 % | 0,247873 |
| Additif TWIN (rangs actuels) | 54,52 % | 0,247736 |
| Équivalent continu | 53,44 % | 0,247883 |
| Rangs retardés de deux jours | 51,11 % | 0,248486 |

TWIN – COMPASS : +1,00 point, IC mensuel apparié 95 % −0,68 à +2,75 points (3/5 années). TWIN – continu : +1,08 point (−0,13 à +2,27; 4/5). TWIN – retardé : +3,41 points (+1,34 à +5,55; 5/5), borne corrigée +1,21 point. Battre le témoin volontairement retardé ne suffit pas à démontrer l’avantage des rangs. Ce rejouement ne confirme pas l’écart initial sur un nouvel échantillon et 70 % n’est pas atteint.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_17_TWIN_CHECK.md) : `298d7efe060be68ea033fb8717413433dc454621`. Tests synthétiques : ratios propres, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. Vecteur additif égal octet pour octet à celui de D1-16. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.twin_check --data input --out daily17`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas rechercher le retard optimal sur les mêmes jours. Tester la stabilité d’un changement de régime de volume à travers des observations consécutives, à quantité et rang terminal comparables.
