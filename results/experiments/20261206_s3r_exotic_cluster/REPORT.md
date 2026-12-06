# H1-109 · CLUSTER : la grappe de chocs n'établit pas de gain
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/fc12b928cbfe0c0759314a633cd18b379f498e83/research/s3r_exotic/PROTOCOL_109_CLUSTER.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/cluster.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables pour les nouveaux champs, tous gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| cluster | 55,6575 % | 0.2456500 |
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| reverse | 55,6961 % | 0.2456214 |
| rich | 55,6270 % | 0.2456571 |
| small | 55,6759 % | 0.2456591 |
| topcount | 55,4789 % | 0.2456278 |
| whole | 55,5427 % | 0.2455992 |

**55,6575 % contre 55,7143 %** pour CUT (IC apparié mensuel 95 % -0.148 à 0.033 point). Le témoin inversé atteint 55,6961 %, le témoin à quatre plus grands modules 55,4789 %, le codage riche 55,6270 %. Le bras principal bat CUT 1/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.
 
CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de seuil causal, réordonnancement, trou exact et échelle. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.cluster --manifest input-manifest.json --out exotic109`. G1/G2/CX96 documentés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
