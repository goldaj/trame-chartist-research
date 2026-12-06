# D1-39 · CENSOR-D1 : le score dépend fortement de la fin de journée

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/186b9d150af18a05c13e0e20b4f6825f2fcfce24/research/s3r_d1/PROTOCOL_39_CENSOR_D1.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/censor_d1.py). 1 826 clôtures cibles 2017–21 ; mêmes labels et dates que TWIN. La coupe change uniquement les entrées, jamais la mesure de direction clôture UTC réelle → suivante.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| hours1 | 52.52 % | 0.24835 |
| hours3 | 51.17 % | 0.24865 |
| hours6 | 51.68 % | 0.24870 |
| only_price | 51.77 % | 0.24856 |
| only_volume | 53.46 % | 0.24777 |

**54,52 % au complet contre 51,17 % à trois heures de la clôture** (+3,35 points, IC apparié mensuel 95 % +1,29 à +5,44 points). Masquer une seule heure ramène à 52,52 % et six heures à 51,68 % ; le déclin n'est pas monotone mais les trois contrastes passent le seuil annoncé, avec cinq plis annuels sur cinq favorables à l'entrée pleine dans chacun. Masquer seulement les prix ramène à 51,77 % et masquer uniquement le volume à 53,46 %. Ces deux tests gardent l'autre famille de données complète, ce ne sont pas des prévisions précoces. La sensibilité ressemble à [H1-115](../20261206_s3r_exotic_censor/REPORT.md), sans preuve de gain ni de raccourci de marché exploitable.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour masquage prix/volume, invariance d'échelle et causalité ; deux exécutions identiques, TWIN complet reproduit bit à bit avec D1-38. Rejouer FIRSTPASS-38 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.censor_d1 --data input --out daily39`. Aucune réserve ni valeur par date publiée.
