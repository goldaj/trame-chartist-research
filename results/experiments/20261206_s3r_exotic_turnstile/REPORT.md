# H1-105 · TURNSTILE : une heure inhabituellement active ne bat pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/c2456f0c39876ca2a4ed48a9dcd322b76620f2b5/research/s3r_exotic/PROTOCOL_105_TURNSTILE.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/turnstile.py). 43 800 origines de 2017–21 ; mêmes plis, mêmes entrées CUT. 43800 cas disponibles pour le contraste hebdomadaire, tous les cas gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| daily | 55.6259 % | 0.2456465 |
| hour | 55.0115 % | 0.2469129 |
| offset | 55.6551 % | 0.2456362 |
| rich | 55.6714 % | 0.2456029 |
| small | 55.6483 % | 0.2456618 |
| turnstile | 55.6690 % | 0.2456679 |
| whole | 55.5427 % | 0.2455992 |

**55,6690 % contre 55,7143 %** pour CUT (−0,045 point, IC mensuel 95 % -0.227 à 0.132 point). Le résultat est très proche du témoin avec retard de six heures (55,6551 %) et de la valeur notionnelle en plus (55,6714 %). Le bras hebdomadaire ne bat CUT que deux années sur cinq. Rien ne permet d'attribuer un gain directionnel au volume relatif hebdomadaire dans ce test.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de jointure par échéance réelle, égalité, invariance d'échelle et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.turnstile --manifest input-manifest.json --out exotic105`. G1/G2/CX96 documentés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
