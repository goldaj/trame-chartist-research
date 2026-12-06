# H1-104 · SESSION : l'heure civile bat le décalage fixe mais pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/0da5fae15319ee799688d901093078074eb7fcbd/research/s3r_exotic/PROTOCOL_104_SESSION.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/session.py). 43 800 origines de 2017–21 ; mêmes plis, mêmes entrées CUT. Calendrier théorique sans jours fériés, pas une mesure de la présence réelle de participants.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| delayed | 55.6936 % | 0.2456390 |
| fixed | 55.6321 % | 0.2456501 |
| hour | 55.0115 % | 0.2469129 |
| rich | 55.6716 % | 0.2456471 |
| session | 55.6811 % | 0.2456432 |
| small | 55.6506 % | 0.2456523 |
| whole | 55.5427 % | 0.2455992 |

**55,6811 % contre 55,7143 %** pour CUT (−0,033 point, IC mensuel 95 % -0.089 à 0.024 point). Le contexte de New York gagne cinq années sur cinq face à UTC−5, mais ne bat que deux années sur cinq le créneau local décalé, et une seule face à CUT. Le témoin décalé atteint 55,6936 %. Ne pas attribuer un avantage directionnel à l'heure civile seule, ni passer à une sélection de créneaux a posteriori.

CPU NumPy 2.3.5, empreintes H1/M1 et fuseau civil dans les agrégats, résultats annuels. Fixtures de demi-heure, bascule de fuseau, dimanche et invariance du passé. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.session --manifest input-manifest.json --out exotic104`. G1/G2/CX96 documentés dans BRIDGE-06. Aucune réserve ni valeur par cas publiée.
