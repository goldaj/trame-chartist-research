# H1-106 · LATTICE : l'ordre des blocs n'améliore pas la direction

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/5787715f979911c3e50364b878cf2323a7e67944/research/s3r_exotic/PROTOCOL_106_LATTICE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/lattice.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables pour les nouveaux blocs, tous les cas gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| hour | 55.0115 % | 0.2469129 |
| lattice | 55.6583 % | 0.2456353 |
| reverse | 55.6679 % | 0.2456337 |
| rich | 55.7290 % | 0.2455535 |
| small | 55.6617 % | 0.2456320 |
| sorted | 55.6644 % | 0.2456281 |
| whole | 55.5427 % | 0.2455992 |

**55,6583 % contre 55,7143 %** pour CUT (−0,056 point, IC mensuel 95 % -0.142 à 0.036 point). Le bras 6 h est aussi sous ses deux témoins qui conservent le bloc terminal mais réordonnent les cinq précédents. Le multiscale descriptif fait **55,7290 %**, seulement +0,015 point au-dessus de CUT et sans contrôle multiscale attribuant ce gain à l'ordre. Cela ne justifie pas de le promouvoir.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de signe, plat, trou exact, échelle et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.lattice --manifest input-manifest.json --out exotic106`. G1/G2/CX96 documentés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
