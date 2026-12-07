# H1-288 — BOOKREPLAY : les horloges divergent et un carnet perd son état valide

Même [API publique documentée](https://docs.tardis.dev/api/http-api-reference) : deux requêtes autorisées, deux minutes reçues (2020, 2021), comparées à la minute en cache 2019. Trois coupures par minute : 10e, 30e et 50e secondes.

| Date | Messages | États reconstructibles | Coupures comparables | Autres meilleurs prix et tailles avec horloge exchange |
|---|---:|---:|---:|---:|
| 01/07/2019 | 33 | 31 | 3 | 3 |
| 01/07/2020 | 52 | 50 | 3 | 3 |
| 01/07/2021 | 112 | 77 | 2 | 0 |

À la 50e seconde de 2021, l'état n'est plus qualifié. Une ligne invalide a fait perdre le carnet ; 33 deltas au total n'ont pas été appliqués faute d'état, dont un avant le premier snapshot. La classification de l'événement invalidant doit être vérifiée séparément, sans remplissage ou « correction » inventée. Sur 8 coupures comparables, 6 diffèrent pour les meilleurs prix et tailles en retenant l'heure exchange. C'est un résultat sur ces coupures fixées, pas une fréquence généralisable à toutes les heures, ni une preuve de prévision.

Seuls des comptes et booléens sont publiés. Deux exécutions identiques d'après le cache. Protocole `e1e00f802c6322a9af8186f0da6380868c2a8a75`. Code `research/s3r_exotic/bookreplay_h1_288.py` ; `python -m research.s3r_exotic.bookreplay_h1_288 --out exotic288`. [Compteurs et empreintes](metrics.json). Réserves intactes et aucun ordre.
