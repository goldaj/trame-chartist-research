# Réentrée minute : le signe résiste mieux que l’heure

8 759 heures Bitstamp 2021, ancre tenue fixe. À tolérance zéro, la propagation retrouve exactement les 4 058 émissions à 10 pb et 1 578 à 25 pb.

| Seuil | Perturbation | Possible | Certaine | Signe certain | Signe et minute certains |
|---|---:|---:|---:|---:|---:|
| 10 pb | ±1 pb | 4 357 | 3 764 | 3 569 | 2 630 |
| 10 pb | ±2 pb | 4 694 | 3 480 | 3 153 | 1 736 |
| 25 pb | ±1 pb | 1 703 | 1 446 | 1 412 | 1 106 |
| 25 pb | ±2 pb | 1 866 | 1 335 | 1 276 | 823 |

À ±2 pb et seuil 10 pb, seuls 42,8 % des tokens nominaux restent déterminés jusque dans la minute, contre 77,7 % pour le signe seul. C’est une sensibilité à une enveloppe hypothétique indépendante, pas un taux mesuré d’erreur de prix. Ne pas traiter les transitions possibles comme observées. Sans étiquette, réserve fermée. Rejeu : copier l’[outil de lecture/émission VALID](../20261214_valid_two_barrier_reentry_market/valid_two_barrier_reentry_market.py) à côté du [script](valid_reentry_interval_market.py). [Protocole](PROTOCOL.md) · [Mesures](metrics.json).