# Cycle 66 · CANCEL : où les retours opposés se compensent

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a89dfd2ac5e791f4b25cb84e70f3a6cdc1b5b818/research/s3r_exotic/PROTOCOL_66_CANCEL.md). Le token décrit la part de la variation horaire qui s’annule à l’intérieur de blocs de 2 à 15 minutes. Le témoin décalé garde les mouvements ordonnés sauf à la jointure; le témoin permuté garde les mêmes retours mais détruit leur ordre local.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,000 % |
| ORBIT-4 + heure | 55,011 % |
| PIVOT | 55,543 % |
| CUT | 55,714 % |
| CUT + rendement relatif et fréquences de signes | 55,686 % |
| CANCEL (5 échelles) | 55,721 % |
| CANCEL frugal (5 minutes) | 55,658 % |
| Témoin à blocs décalés | 55,651 % |
| Témoin à retours permutés | 55,496 % |

CANCEL dépasse le témoin permuté de +0,225 point dans cinq années sur cinq (IC 95 % apparié +0,084 à +0,363 point). Il ne dépasse pas clairement les blocs simplement décalés (+0,070 point, IC −0,054 à +0,191) ni CUT (+0,007 point, IC −0,142 à +0,153). Le point légèrement supérieur à CUT est trop petit pour changer de référence. Le Brier monte de 0,245642 à 0,245670. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture de variation identique et compensation différente, inversion des signes, série plate, invariance d'échelle et future et neutralité d'une lacune; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.cancel --out exotic66`

**Suite possible :** réintroduire un contexte plus long. Mesurer la densité des clôtures autour du prix courant dans les 24 et 72 heures antérieures, avec ou sans poids de volume et une rotation des volumes comme témoin. Comparer à un rang simple sur la même fenêtre afin de distinguer proximité et position globale.
