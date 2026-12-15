# D1 · Le découpage antiparallèle résiste à une petite perturbation, moins à 10 pb

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). La sonde allonge ou réduit un seul log-milieu de bougie H2 à la fois, sans toucher les clôtures. Le protocole parle de « HS » : ce sont bien les huit bougies de deux heures (« H2 ») déjà utilisées dans le pilote.

| Perturbation du milieu | Frontière déplacée ou perdue 2020 / 2021 | Nouvelle émission 2020 / 2021 |
|---|---:|---:|
| 1 pb | 3/22 · 1/28 | 2 · 2 |
| 5 pb | 8/22 · 6/28 | 9 · 6 |
| 10 pb | 11/22 · 11/28 | 25 · 11 |

C’est l’union des effets observés sur 16 perturbations par fenêtre, pas une fréquence d’erreur mesurée sur les prix et pas une étude de tick. Les signes de clôture ne bougent jamais. Le précontrôle UTC local (3 cas, dont deux transitions d’heure américaine) et les contrôles de préfixe pour les sondes passent. Les origines sont celles du pilote : 366 en 2020 et 364 en 2021. Aucun apprentissage ni aucun label chargé ; aucun score de prévision nouveau. Le résultat synthétique 124/129 ne s’extrapole pas à 1 pb. À 10 pb, la sensibilité et la faible couverture rendent plus utile un témoin apparié par marge qu’un nouvel ajustement immédiat.

Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Le second fichier sert uniquement à épingler les dates de prévision.
