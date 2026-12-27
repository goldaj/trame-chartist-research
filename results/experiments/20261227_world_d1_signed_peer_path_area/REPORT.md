# Aire antisymétrique entre cible et majorité des pairs

[Protocole](PROTOCOL.md) gelé au commit 8b3f232f53c608f0c681c6efb889916fde356fc2. 64 ajustements, fixtures PASS et 16 hashes ; 4 cibles, deux fenêtres. BA en %.

| Cible/fenêtre | LAST | COUNT | VOL | AREA | JOINT-COUNT | PERM | PERM-COUNT | ENDPOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51.005 | 51.968 | 51.823 | 47.662 | 49.327 | 47.516 | 47.633 | 45.240 |
| ETH 2019–2019 | 56.510 | 53.396 | 54.944 | 48.241 | 52.259 | 56.510 | 54.149 | 53.708 |
| XRP 2019–2019 | 58.100 | 56.689 | 54.947 | 58.100 | 56.727 | 58.100 | 55.822 | 55.106 |
| LTC 2019–2019 | 53.709 | 53.724 | 53.709 | 53.709 | 52.462 | 52.095 | 52.748 | 53.551 |
| BTC 2020–2021 | 57.362 | 59.011 | 56.595 | 54.567 | 50.247 | 57.362 | 56.183 | 55.487 |
| ETH 2020–2021 | 55.271 | 55.506 | 55.271 | 55.271 | 55.132 | 55.271 | 55.807 | 57.937 |
| XRP 2020–2021 | 56.684 | 57.538 | 56.684 | 56.684 | 56.801 | 56.684 | 55.746 | 55.876 |
| LTC 2020–2021 | 53.245 | 51.533 | 52.535 | 53.245 | 49.684 | 53.245 | 50.596 | 54.784 |

BTC 2020/21 AREA54,567 et JOINT-COUNT50,247 vs COUNT59,011 ; PERM57,362 exact LAST, PERM-COUNT56,183. 387/731 symboles AREA/PERM discordants mais ordre authentique en retrait. ETH ENDPOINT (sans aire) 57,937 vs LAST55,271 (borne +.620 pp) et COUNT55,506 (borne +.150 pp), mais 2019 ENDPOINT53,708 vs LAST56,510 ; pas transport. LTC ENDPOINT54,784 vs COUNT51,533 borne +.248, mais vs LAST borne négative. Aucun gain du mécanisme antisymétrique confirmé. L'aire des signes n'identifie pas causalité économique. [Agrégats](metrics.json), [code](run.py), pas réserve ni promotion.
