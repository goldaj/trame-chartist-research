# D1-19 · KNOTDAY

**54,17 % contre 54,52 % pour TWIN additif.** Les fermetures imbriquées à pas de deux heures ne font pas mieux que les mêmes symboles sans pile ni que le net seul avec la part de grands symboles. Même 1 826 clôtures cibles 2017–21, cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif TWIN | 54,52 % | 0,247736 |
| Net et part de grands symboles | 54,56 % | 0,247687 |
| KNOTDAY | 54,17 % | 0,247627 |
| File sans pile | 54,33 % | 0,247766 |
| Ordre permuté | 54,30 % | 0,247694 |
| Frugal, fermetures imbriquées seules | 54,39 % | 0,247685 |

KNOTDAY – additif : −0,35 point, IC mensuel apparié 95 % −1,21 à +0,54 point (1/5 années). KNOTDAY – net et part : −0,39 point (−1,23 à +0,48; 0/5). KNOTDAY – file : −0,15 point (−1,00 à +0,67; 1/5). Comme en H1, l’avantage synthétique de la pile ne se traduit pas en progrès mesuré sur l’historique BTC. 70 % non atteint.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_19_KNOTDAY.md) : `0e46538916ea931b1240cb2f3dad5a86d7f6ac91`. Tests synthétiques : file comparée à la pile, bloc de deux heures et conservation du net, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.knotday --data input --out daily19`. Aucun prix ou cas unitaire publié.

**Suite** : refaire l’audit apparié des variantes D1 maintenant que l’additif TWIN et ses contrôles existent. Isoler l’écart descriptif, les témoins et l’incertitude simultanée sans ouvrir la réserve.
