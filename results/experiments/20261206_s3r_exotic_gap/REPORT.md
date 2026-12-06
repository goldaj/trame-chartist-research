# H1-113 · GAP : les ouvertures horaires ne montrent pas de gain robuste
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/3710ddb55837d9a94c7c5b238016fca1ef181abe/research/s3r_exotic/PROTOCOL_113_GAP.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/gap.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables jusqu'à 24 h, tous gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| gap | 55,7104 % | 0.2456652 |
| hour | 55,0115 % | 0.2469129 |
| permuted | 55,6767 % | 0.2456648 |
| reflected | 55,7060 % | 0.2456652 |
| rich | 55,6849 % | 0.2456752 |
| small | 55,6980 % | 0.2456561 |
| whole | 55,5427 % | 0.2455992 |

**55,7104 % contre 55,7143 %** pour CUT (IC apparié mensuel 95 % -0.075 à 0.072 point). Le témoin à écarts permutés atteint 55,6767 %, celui à écarts de signe inversé 55,7060 %, le codage riche 55,6849 %. Les deux témoins maintiennent les clôtures et les bornes : leurs ouvertures sont contrefactuelles, pas des observations négociées. Le bras principal bat CUT 3/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.
 
CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de comblement, égalité, échelle, trou exact et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.gap --manifest input-manifest.json --out exotic113`. Aucune réserve ni valeur par cas publiée.
