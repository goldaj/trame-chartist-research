# H1-114 · IMBALANCE : la pondération par classes ne montre pas de gain robuste
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/06812dc4213b385c1ed0e8d123cf7b369579ff6a/research/s3r_exotic/PROTOCOL_114_IMBALANCE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/imbalance.py). 43 800 origines de 2017–21 ; mêmes plis, mêmes entrées CUT et même seuil pour tous. Le Ridge reproduit exactement le résultat de CUT-54.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| balanced | 55,4595 % | 0.2458501 |
| half | 55,4576 % | 0.2458506 |
| hour | 55,0115 % | 0.2469129 |
| permuted | 55,4602 % | 0.2458505 |
| ridge | 55,7143 % | 0.2456420 |
| uniform | 55,4647 % | 0.2458511 |

**55,4595 % contre 55,7143 %** pour Ridge CUT (IC apparié mensuel 95 % -0.471 à -0.042 point). La logistique uniforme atteint 55,4647 %, les poids permutés 55,4602 %, la demi-pondération 55,4576 %. Le bras principal bat CUT 0/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures constante et équivalence sur un TRAIN équilibré. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer CUT-54 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.imbalance --manifest input-manifest.json --out exotic114`. Aucune réserve ni valeur par cas publiée.
