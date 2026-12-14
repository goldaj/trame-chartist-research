# H+1 · Les rangs stabilisent la fréquence sans relever la direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit et test | CUT | Fixe | Rang 24 h | Rang 168 h |
|---|---:|---:|---:|---:|
| Long, 2020 (8 760 h) | 56,819 % | 56,749 % | 56,852 % | 56,797 % |
| Long, 2021 (8 759 h) | 53,813 % | 53,778 % | 53,803 % | 53,790 % |
| Récent, 2021 (8 759 h) | 53,813 % | 53,825 % | 53,724 % | 53,688 % |

Le rang 168 h **émet 1 444 / 1 432 fois** en 2020/21, mais ne change que 6 / 8 décisions au fit long, avec 2/4 et 3/5 réparations/dégradations. Au meilleur écart ponctuel 2020 (+0,033 pt pour le rang 24 h), le quantile bas reste négatif (−0,045 pt). En même support d’émissions, 956 / 762 origines au fit long, le rang 168 h ne dépasse pas CUT ; le témoin par dernier signe aux mêmes émissions ne le dépasse pas non plus. Le résultat confirme qu’une fréquence plus stable ne garantit pas une meilleure sélection des décisions. Pas de retouche du seuil ni de réserve.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.