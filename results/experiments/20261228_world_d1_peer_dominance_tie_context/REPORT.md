# Monde J+1 — dominance des pairs robuste aux départages

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/24f804b536f73b2106353b8502e35fd91a7c3efd). 16 807 fixtures, 6 000 signes ROB≠COARSE ; le minimum et le maximum des départages opposés valent exactement B−T/B+T. 16 fichiers natifs vérifiés, cohortes communes 330/695 TRAIN et 365/731 DEV, deux replays identiques SHA256 9cedcc51ff3701b5c66bcb064299d3490801cbfa0f1766a8827735fe5e16051e. Bilan de dominance sur six rendements, pas nouvelle horloge.

| Actif/DEV | LAST | COUNT | OWN-ROB | OWN-COARSE | OWN-EXACT | PEER-ROB | PEER-COARSE | PEER-EXACT | PEER-LAG | JOINT-ROB | JOINT-COARSE | JOINT-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.968 | 53.516 | 53.848 | 53.250 | 49.695 | 46.401 | 48.331 | 56.906 | 53.716 | 46.604 | 51.540 |
| BTC 2020–21 | 57.362 | 59.011 | 54.509 | 59.274 | 53.483 | 53.265 | 59.415 | 54.123 | 54.429 | 53.556 | 55.490 | 53.872 |
| ETH 2019 | 56.510 | 53.396 | 56.343 | 55.354 | 54.473 | 54.953 | 56.519 | 51.690 | 50.161 | 54.012 | 57.410 | 51.631 |
| ETH 2020–21 | 55.271 | 55.506 | 54.732 | 56.640 | 56.528 | 54.953 | 55.451 | 54.775 | 51.387 | 54.222 | 55.051 | 51.816 |
| XRP 2019 | 58.100 | 56.689 | 55.271 | 59.480 | 56.833 | 53.356 | 54.133 | 51.998 | 54.585 | 55.694 | 52.760 | 55.830 |
| XRP 2020–21 | 56.684 | 57.029 | 56.440 | 54.870 | 54.023 | 56.157 | 54.300 | 53.369 | 56.198 | 54.846 | 51.115 | 53.653 |
| LTC 2019 | 53.709 | 54.332 | 52.808 | 54.692 | 52.965 | 52.845 | 53.303 | 51.374 | 54.197 | 52.462 | 51.974 | 52.523 |
| LTC 2020–21 | 53.245 | 51.533 | 51.999 | 52.449 | 51.703 | 52.521 | 51.581 | 53.159 | 50.584 | 49.246 | 54.285 | 50.171 |

BTC 2020/21 : **PEER-COARSE 59,415 % vs COUNT 59,011 %, 99R/95H**, borne −2,835 pp. OWN-COARSE 59,274 %, +6 net, borne −2,228, donc même les deux meilleurs scores ne sont pas établis. PEER-ROB 53,265 %, 132R/167H (−35 net, borne−10,337) ; les codes peer ROB divergent de COARSE, EXACT et LAG sur 495/510/372 origines. La garde de robustesse retire de l'information descriptive, sans établir que ce qui reste est plus prédictif.

BTC 2019 PEER-LAG 56,906 % vs COUNT51,968 (borne+1,766 pp ; vs LAST +2,041), mais 54,429 vs59,011 en 2020/21. ETH 2019 OWN-ROB/PEER-COARSE/JOINT-COARSE ont borne positive contre COUNT faible mais négative contre LAST. Pas de transfert entre ères ; aucun résultat ne justifie une sélection sur monitoring. 96 évaluations, aucune promotion, aucun score indépendant à60 %, aucune réserve. Reproduction `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Prix, poids et décisions individuelles non publiés.
