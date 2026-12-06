# H1-111 · SADDLE : le chevauchement ne montre pas de gain robuste
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/5292c3cf13a0cd6d9f14b7a40411edf069f10270/research/s3r_exotic/PROTOCOL_111_SADDLE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/saddle.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables pour les nouveaux champs, tous gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| center | 55,4578 % | 0.2456895 |
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| mirror | 55,1301 % | 0.2457749 |
| rich | 55,7020 % | 0.2456749 |
| saddle | 55,7411 % | 0.2456860 |
| small | 55,6917 % | 0.2456788 |
| whole | 55,5427 % | 0.2455992 |

**55,7411 % contre 55,7143 %** pour CUT (IC apparié mensuel 95 % -0.112 à 0.156 point). Le témoin centré atteint 55,4578 %, le témoin réfléchi 55,1301 %, le codage riche 55,7020 %. Le bras principal bat CUT 2/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.
 
CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de chevauchement, intervalle plat, échelle, trou exact et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.saddle --manifest input-manifest.json --out exotic111`. Aucune réserve ni valeur par cas publiée.
