# H1-121 · MARKBASE : quelle part du score explique un simple écart terminal ?
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/023f73a6f17f7a71eb0f9e512ffdfbff68a27cca/research/s3r_exotic/PROTOCOL_121_MARKBASE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/markbase.py). 43 800 origines de 2017–21 ; mêmes labels et dates que CUT. Aucun autre label utilisé.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| early | 54,9920 % | 0.2468893 |
| hour | 55,0115 % | 0.2469129 |
| markbase | 55,0373 % | 0.2466199 |
| solo | 52,8864 % | 0.2492306 |
| whole | 55,5427 % | 0.2455992 |
| Signe opposé à l'écart, sans fit | 52.8453 % | — |

Ajouter deux champs (écart terminal signé et son signe) à ORBIT-4 + heure donne **55,0373 % contre 55,0115 %** pour cette base sans écart (IC apparié mensuel 95 % -0.400 à 0.419 point). Le témoin à écart antérieur fait 54,9920 %, l'écart seul 52,8864 %, CUT 55,7143 %. Aucun gain attribuable selon le test commun aux trois comparaisons. La règle de signe est un témoin frugal, pas une assertion sur une stratégie échangeable ni sur le carnet de marché.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats par pli. Fixtures de signe, échelle, écart antérieur, absence de futur, CUT bit à bit. Deux exécutions donnent les mêmes agrégats et sorties privées. Rejouer CUT-54 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.markbase --manifest input-manifest.json --out exotic121`. Aucune réserve ni cas individuel publié.
