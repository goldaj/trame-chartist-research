# D1-336 DISPUTE — écouter l’opposition quand elle serait utile

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/dispute_d1.py) · [Agrégats](metrics.json) · [Pool gelé D1-335](../20261207_s3r_d1_grammarrout/REPORT.md)

Sélecteur appris seulement lorsque le pool oppose au moins une direction à TWIN. Il choisit TWIN ou un véritable candidat opposé, pas une prévision synthétique. Il voit les marges du vote et la forme des 72 dernières heures. Le témoin reçoit le même vote avec la forme d'il y a une semaine. Le pool est exactement celui de D1-335.

| Bras sur 1 826 jours | Précision directionnelle équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Prix seul | 54,410 % |
| Vote seul | 53,742 % |
| Vote avec prix retardé | 53,317 % |
| Vote et prix contemporains | 52,750 % |

1 104 désaccords, 990 ajustables. Pour la fusion, 96 réparations et 124 dégradations ; −1,771 point face à TWIN (IC95 mensuel [−3,653 ; −0,065]). Perte de prévision 0,994921 bit/origine contre 0,993464 TWIN. Pas de preuve que les quatre champs de vote et trois champs de trajectoire reconnaissent le bon moment pour changer ; l'apprentissage conditionnel sur désaccord n'apporte pas de gain dans cette version. Distinguer d'un test qui introduirait de nouvelles décisions, et ne pas optimiser le seuil sur ces jours.

Bitstamp 2017–21, deux répétitions exactes, 20 jours d'embargo, 90 TRAIN en désaccord, 2 000 rééchantillonnages mensuels (seed 20261207), aucune réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/dispute_d1.py daily336/a` avec archives D1-335 inchangées.
