# D1-07 · ECHO-D1

**53,40 %** de précision équilibrée contre 53,47 % pour le produit quotidien simple. Deux jours homologues, mis à la même échelle, n’apportent pas d’avantage établi sur la direction à J+1. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Produit quotidien ajouté | 53,47 % | 0,248116 |
| ECHO-D1, six champs | 53,40 % | 0,248214 |
| Frugal, produit moyen sur 6 h | 53,47 % | 0,248117 |
| Témoin, rotation de 6 h | 52,44 % | 0,248663 |

ECHO – quotidien : −0,07 point, IC mensuel apparié 95 % −1,42 à +1,33 point (3/5 années). ECHO – rotation : +0,96 point (−0,82 à +2,77; 4/5). Le vrai alignement paraît moins mauvais que le décalage, mais le contraste avec les témoins, dont la version quotidienne simple, ne satisfait pas le protocole. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_07_ECHO_D1.md) : `43dfea85654a9b806f2cabbdc0a91f224630b7ec`. Tests synthétiques : concordance, anti-concordance, invariance du multiensemble sous rotation, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.echo_d1 --data input --out daily07`. Aucun prix ou cas unitaire publié.

**Suite** : passer de la concordance proportionnelle à une grammaire des suites de signes (longueurs des épisodes de même sens, densité de bascules, différence entre la clôture et le début du dernier épisode). Comparer à l’alphabet sans ordre et au score directionnel simple.
