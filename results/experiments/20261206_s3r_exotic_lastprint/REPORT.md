# H1-117 · LASTPRINT : dernier point contre médiane de clôture
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/44c2b966b08c549328017b0ea2071bcdafc9cd51/research/s3r_exotic/PROTOCOL_117_LASTPRINT.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/lastprint.py). 43 800 origines H1 2017–21 ; mêmes labels et dates que CUT.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| laggap | 54,9413 % | 0.2466343 |
| lastprint | 54,9774 % | 0.2466040 |
| median3 | 55,0937 % | 0.2463405 |
| median5 | 54,9413 % | 0.2466342 |
| whole | 55,5427 % | 0.2455992 |

**La médiane à cinq clôtures fait 54,9413 %**. Ajouter l'écart signé du dernier prix à la médiane rouvre le score à **54,9774 %**, contre **55,7143 %** pour CUT plein (IC apparié mensuel 95 % -1.113 à -0.334 point). Le témoin à écart antérieur fait 54,9413 %. La médiane à trois clôtures fait 55,0937 %. Pas de nouvelle référence selon les trois contrastes verrouillés. L'écart au terminal peut être associé au fait que la cible elle-même est définie entre clôtures réelles. Cela ne prouve ni une différence entre carnets ni un mouvement réplicable en production.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats par pli. Fixtures sur dernier point, échelle, trous, causalité et CUT enregistré identique. Double replay exact. Rejouer CUT-54 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.lastprint --manifest input-manifest.json --out exotic117`. Aucune réserve ni prédiction individuelle publiée.
