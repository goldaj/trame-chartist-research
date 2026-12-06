# H1-119 · MAGNITUDE : apprendre le mouvement continu avant d'en prédire le signe
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/5d61483db0c65951a72a215b3915eb80648d7d26/research/s3r_exotic/PROTOCOL_119_MAGNITUDE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/magnitude.py). 43 800 origines de 2017–21 ; mêmes entrées CUT, mêmes labels de notation et même seuil pour tous. Le Ridge reproduit exactement le résultat de CUT-54.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| binaryshort | 55,5312 % | 0.2455863 |
| hour | 55,0115 % | 0.2469129 |
| magnitude | 55,1584 % | 0.2467906 |
| perm | 54,9196 % | 0.2471938 |
| ridge | 55,7143 % | 0.2456420 |
| wide | 55,2499 % | 0.2461539 |

**55,1584 % contre 55,7143 %** pour Ridge CUT (IC apparié mensuel 95 % -0.973 à -0.153 point). Le Ridge binaire sur le fit raccourci atteint 55,5312 %, les amplitudes permutées 54,9196 %, la plage de troncature élargie 55,2499 %. Le bras principal bat CUT 1/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de plat, monotonie, aucune dépendance aux labels SCORE et chronologie. Un premier assemblage avait substitué à la matrice des rendements historiques la cible auxiliaire et s'est arrêté sur leurs formes incompatibles avant ajustement ; correction de nom sans modifier le protocole. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer CUT-54 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.magnitude --manifest input-manifest.json --out exotic119`. Aucune réserve ni valeur par cas publiée.
