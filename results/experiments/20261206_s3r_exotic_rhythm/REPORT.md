# H1-102 · RHYTHM : le volume aux minutes rondes n'aide pas de façon robuste

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/b44d82df5c1ff3324fe9fa57e9b7f0fcb4f43892/research/s3r_exotic/PROTOCOL_102_RHYTHM.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/rhythm.py). 43 800 origines de 2017–21 ; 43 796 heures utilisables pour les nouveaux champs, quatre mises à zéro, aucun retrait.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| hour | 55.0115 % | 0.2469129 |
| rhythm | 55.7195 % | 0.2456410 |
| rich | 55.6999 % | 0.2456424 |
| rotation | 55.7118 % | 0.2456432 |
| shuffled | 55.6959 % | 0.2456438 |
| small | 55.7127 % | 0.2456413 |
| whole | 55.5427 % | 0.2455992 |

Marquer les volumes signés et non signés à des positions multiples de 5 ou 15 donne **55,7195 % contre 55,7143 %** pour CUT (+0,0052 point ; IC apparié mensuel 95 % −0,0193 à +0,0325 point). Le résultat ne tient ni sur les cinq années (2/5 face à CUT) ni aux bornes corrigées, et la phase décalée fait aussi 55,7118 %. Huit champs séparant les deux demi-heures font 55,6999 %. Le signal à ces positions n'est pas attribuable de façon robuste, même avec la comparaison sur cohorte stricte.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats par pli dans les agrégats. Fixtures d'échelle, causalité, disponibilité de la minute, volume nul et concentration injectée. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.rhythm --manifest input-manifest.json --out exotic102`. G1/G2/CX96 comparés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
