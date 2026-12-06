# D1-16 · TWIN

**54,17 % de précision équilibrée**, sous le socle additif à **54,52 %**. L'addition de rangs de volume et de variation sans interactions produit un écart brut de +1,00 point sur COMPASS-D1. Ce n'est pas le contraste primaire préinscrit, ni une amélioration confirmée. Même 1 826 clôtures cibles 2017–21, cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Prix seul | 53,14 % | 0,247766 |
| Volume seul | 53,70 % | 0,247872 |
| Additif prix + volume | 54,52 % | 0,247736 |
| TWIN, trois interactions | 54,17 % | 0,247552 |
| Témoin à volume retardé | 54,43 % | 0,247781 |
| Frugal, produit seul | 53,61 % | 0,247682 |

TWIN – additif : −0,35 point, IC mensuel apparié 95 % −1,95 à +1,31 point (2/5 années). TWIN – prix seul : +1,03 point (−0,64 à +2,64; 3/5). TWIN – retardé : −0,25 point (−2,38 à +1,78; 2/5). Aucun des contrastes primaires ne satisfait le protocole. Le meilleur score brut parmi ces variantes appartient à l’additif, pas aux interactions. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_16_TWIN.md) : `c3b845a84f01a87026810bcb90e91408ac1f8198`. Tests synthétiques : rang connu, jour de volume non qualifié neutralisé, échelle et futur invariants; matrices horaires de volume et de prix alignées. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.twin --data input --out daily16`. Aucun prix ou cas unitaire publié.

**Suite** : préinscrire une ablation des rangs additifs face à des rangs retardés et à leurs équivalents continus. Conserver « +1,00 point » comme observation exploratoire, sans ouvrir de validation réservée ni la présenter comme confirmation.
