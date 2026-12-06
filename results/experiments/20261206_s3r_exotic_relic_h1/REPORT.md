# H1-112 · RELIC-H1 : l’âge des extrêmes ne montre pas de gain robuste
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/ad411536bc79ccc6942a4bb6b496a1cc29adad80/research/s3r_exotic/PROTOCOL_112_RELIC_H1.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/relic_h1.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables jusqu'à 96 h, tous gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| level | 55,5816 % | 0.2455717 |
| permuted | 55,6266 % | 0.2456328 |
| relic | 55,4155 % | 0.2454658 |
| rich | 55,5729 % | 0.2453985 |
| small | 55,4166 % | 0.2455232 |
| whole | 55,5427 % | 0.2455992 |

**55,4155 % contre 55,7143 %** pour CUT (IC apparié mensuel 95 % -0.533 à -0.080 point). Le témoin à passé permuté et terminal inchangé atteint 55,6266 %, le témoin qui ne garde que les niveaux 55,5816 %, le codage riche 55,5729 %. Le bras principal bat CUT 1/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.
 
CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de records, terminal conservé, échelle, trou exact et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.relic_h1 --manifest input-manifest.json --out exotic112`. Aucune réserve ni valeur par cas publiée.
