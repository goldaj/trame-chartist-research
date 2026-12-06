# D1-09 · MASS

**53,43 % de précision équilibrée contre 53,98 % pour le témoin redistribué**. La concentration observée par sens ne fait pas mieux que les contrôles. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif (net, fréquence, concentration totale) | 53,50 % | 0,248097 |
| MASS | 53,43 % | 0,248081 |
| Frugal, différence de concentration | 53,77 % | 0,248071 |
| Témoin, amplitudes redistribuées | 53,98 % | 0,248126 |

MASS – additif : −0,08 point, IC mensuel apparié 95 % −0,63 à +0,51 point (2/5 années). MASS – redistribution : −0,55 point (−1,15 à −0,01; 1/5). MASS – frugal : −0,35 point (−0,85 à +0,12; 2/5). Le témoin casse l'attribution au signal étudié. Son maximum descriptif n'est ni un progrès confirmé, ni un candidat retenu.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_09_MASS.md) : `453f0701886a86fd807cd14410dc8ebbdae9b8e6`. Tests synthétiques : concentrations connues, invariance du témoin aux masses par signe, signes et zéros conservés, invariances prix et futur. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.mass --data input --out daily09`. Aucun prix ou cas unitaire publié.

**Suite** : après neuf cycles, quantifier le risque de faux « meilleur score » sur ce seul panel. Audit des prévisions archivées, comparaison simultanée à COMPASS-D1, nombre de prévisions directionnelles distinctes, sans sélectionner un modèle ni lire la réserve.
