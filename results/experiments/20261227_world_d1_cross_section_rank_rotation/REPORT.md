# Rotations du rang transversal des actifs

[Protocole](PROTOCOL.md) gelé au commit fbe195af5780f8612b9ec25a278528cafc343a30. 64 ajustements, comparaison exacte des rendements fractionnaires, égalités non départagées, 16 SHA, fixtures PASS. BA en %.

| Cible/fenêtre | LAST | COUNT | RANK | MOVE | CHURN | COUNT-MOVE | LAG-MOVE | RANK-MOVE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51.005 | 51.968 | 49.573 | 51.119 | 50.356 | 51.219 | 50.670 | 50.373 |
| ETH 2019–2019 | 56.510 | 53.396 | 54.855 | 56.510 | 51.260 | 50.954 | 56.510 | 52.963 |
| XRP 2019–2019 | 58.100 | 56.689 | 51.078 | 53.213 | 52.956 | 57.315 | 54.321 | 53.756 |
| LTC 2019–2019 | 53.709 | 53.724 | 52.440 | 53.709 | 51.599 | 49.782 | 53.709 | 52.162 |
| BTC 2020–2021 | 57.362 | 59.011 | 56.739 | 52.862 | 52.545 | 54.859 | 53.795 | 57.307 |
| ETH 2020–2021 | 55.271 | 55.506 | 52.450 | 55.271 | 54.094 | 55.464 | 55.271 | 52.508 |
| XRP 2020–2021 | 56.684 | 57.538 | 56.684 | 56.684 | 55.159 | 57.097 | 56.684 | 57.083 |
| LTC 2020–2021 | 53.245 | 51.533 | 53.245 | 53.245 | 53.058 | 51.478 | 53.245 | 51.450 |

BTC 2020/21 543/731 changements de rang, MOVE52,862 et COUNT-MOVE54,859 % vs COUNT59,011 %, RANK seul56,739, RANK-MOVE57,307 vs LAST57,362. ETH/XRP/LTC MOVE et LAG-MOVE reproduisent EXACTEMENT LAST en 2020/21 ; aucune variante ne bat LAST avec borne positive sur les huit couples. Changer de rang des rendements n'est pas changer de signe de prix, mais ce token n'apporte pas de décision utile confirmée. [Agrégats](metrics.json), [code](run.py), pas réserve ni promotion.
