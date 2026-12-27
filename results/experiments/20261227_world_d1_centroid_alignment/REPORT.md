# Token monde · Centroïdes propres et alignement des pairs

64 ajustements, quatre actifs Bitstamp BTC/ETH/XRP/LTC, 16 SHA vérifiés, fixtures réussies, 342/365 puis 707/731 TRAIN/TEST, pas d'acquisition réseau, aucune réserve. Ancre moyenne géométrique des 20 clôtures précédentes, pondérée (W), égale (E) ou volume inversé (REV). Ce n'est pas le vrai VWAP, cible USD inchangée.

| Actif | TEST | LAST | OWN-E | OWN-W | PEER-E | PEER-W | PEER-REV | PEER-W-LAG | BOTH-W |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 51.005 % | 51.005 % | 51.005 % | 51.005 % | 51.005 % | 51.005 % | 50.044 % |
| ETH | 2019 | 56.510 % | 52.515 % | 53.387 % | 56.510 % | 54.787 % | 55.032 % | 56.510 % | 51.858 % |
| XRP | 2019 | 58.100 % | 58.100 % | 58.100 % | 58.100 % | 58.100 % | 58.100 % | 58.100 % | 56.026 % |
| LTC | 2019 | 53.709 % | 53.709 % | 53.709 % | 52.335 % | 53.716 % | 53.146 % | 53.116 % | 53.761 % |
| BTC | 2020–2021 | 57.362 % | 52.574 % | 52.127 % | 57.362 % | 52.872 % | 53.298 % | 57.362 % | 52.400 % |
| ETH | 2020–2021 | 55.271 % | 55.271 % | 55.271 % | 55.271 % | 55.271 % | 55.271 % | 51.462 % | 53.986 % |
| XRP | 2020–2021 | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 57.079 % |
| LTC | 2020–2021 | 53.245 % | 53.245 % | 53.245 % | 53.245 % | 52.404 % | 52.679 % | 49.548 % | 55.028 % |

| Actif | TEST | pairs W ≠ own W | pairs W ≠ E | pairs W ≠ REV | pairs W ≠ retard | PEER-W changements vs LAST | Δ borne vs LAST (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 91 | 12 | 21 | 59 | 0 | 0.000 |
| ETH | 2019 | 60 | 9 | 11 | 66 | 64 | -4.452 |
| XRP | 2019 | 102 | 6 | 7 | 52 | 0 | 0.000 |
| LTC | 2019 | 74 | 11 | 21 | 57 | 71 | -2.441 |
| BTC | 2020 | 101 | 20 | 25 | 115 | 265 | -7.111 |
| ETH | 2020 | 108 | 24 | 31 | 108 | 0 | 0.000 |
| XRP | 2020 | 133 | 28 | 30 | 122 | 0 | 0.000 |
| LTC | 2020 | 77 | 20 | 20 | 137 | 176 | -3.197 |

- BTC 2019, six raffinements (sauf BOTH-W) retrouvent exactement LAST 51,005 %. 2020/21 PEER-E et retard identiques à LAST 57,362 %, PEER-W 52,872 %, borne −7,111 pp ; PEER-REV 53,298 % même légèrement devant. Les 20/731 discordances PEER-W/E ne correspondent pas aux 265 changements de prévision, car les orientations sont apprises indépendamment en TRAIN. BOTH-W 52,400 %.
- ETH 2020/21 les cinq raffinements propres et pairs contemporains sont exactement LAST 55,271 %, le retard et BOTH-W dégradent. XRP six, puis BOTH-W 57,079 % contre LAST 56,684 %, borne −0,388 pp. LTC BOTH-W 55,028 % contre LAST 53,245 %, borne −0,152 pp, ne dépasse pas le témoin inversé de façon établie (borne −0,856 pp). Aucun bras n'a une borne positive contre LAST sur aucun couple actif/fenêtre.
- L'alignement d'ancres est un token distinct de la direction, mais l'ordre réel des poids n'apporte pas de valeur indépendante démontrée. Pas de promotion, pas de retune. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
