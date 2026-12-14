# Quatre grilles minute ne suffisent pas à certifier le premier sens

303 fenêtres Bitfinex identiques, point 405, aucune étiquette.

| | 0,1 BTC | 1 BTC |
|---|---:|---:|
| Inversions fines | 146 | 120 |
| Au moins une phase (certificat dans la fenêtre) | 123 | 104 |
| Quatre phases au même signe | 51 | 63 |
| Même signe chez les quatre mais opposé au premier fin | 4 | 4 |
| Certificats phase×fenêtre après la limite (exclus) | 6 | 13 |

Les délais médians par phase sont de 48 à 63 secondes par rapport au premier basculement fin. C’est le délai de certification sur une horloge simulée, pas une mesure de réception. L’accord multi-phases réduit la couverture et ne garantit même pas le premier sens. Le candidat ne doit pas être transféré tel quel entre transactions et bougies. Pas d’ajustement, ni de score ; réserve fermée.

[Protocole](PROTOCOL.md) · [Code](valid_quantum_grid_phase.py) · [Mesures](metrics.json).