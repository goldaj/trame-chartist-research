# H1-103 · BALANCE : la concentration du volume autour du prix final n’aide pas

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/24ecd1194991f4b969541d99b5c6cb6341f811e7/research/s3r_exotic/PROTOCOL_103_BALANCE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/balance.py). 43 800 origines de 2017–21 ; mêmes plis, entrées de base et décodage que CUT. Volumes rattachés au prix de clôture des minutes : approximation, pas un prix moyen réellement échangé.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| balance | 55.4504 % | 0.2456988 |
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| hour | 55.0115 % | 0.2469129 |
| rich | 55.3692 % | 0.2456848 |
| shuffled | 55.5800 % | 0.2456603 |
| small | 55.4166 % | 0.2456748 |
| uniform | 55.6291 % | 0.2455416 |
| whole | 55.5427 % | 0.2455992 |

**55,4504 % contre 55,7143 %** pour CUT (−0,264 point, IC apparié mensuel 95 % -0.474 à -0.052 point). Le témoin à poids unitaires fait 55,6291 % et les volumes décalés 55,5800 %. Une seule des cinq années est meilleure face à chacun des trois contrôles. Ajouter deux échelles fait moins bien (55,3692 %). Ce test ne montre pas de valeur ajoutée à pondérer les rangs de la clôture par ce proxy de volume.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats par pli dans les agrégats. Tests : volume concentré, fenêtre plate, volume nul, changement d'échelle, jointure minute, causalité. Deux exécutions reproduisent agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.balance --manifest input-manifest.json --out exotic103`. G1/G2/CX96 documentés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
