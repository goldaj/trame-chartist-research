# WORLD · Le calendrier suffirait-il autour des annonces ?

| Informations injectées avec le recul | H+1 top 1 / 5 / 20 (17) | J+1 top 1 / 5 / 20 (17) |
|---|---:|---:|
| Aucune, modèle gelé | 0 / 0 / 0 | 0 / 0 / 0 |
| Statut vrai des deux blocs macro, pas la valeur | 0 / 1 / 2 | 0 / 0 / 0 |
| Statut et valeur vrais des deux blocs macro | 0 / 1 / 3 | 0 / 0 / 2 |

Même le scénario irréalisable qui connaît toutes les valeurs macro ne retrouve pas un seul jeton entier en tête avec les trois lecteurs de marché inchangés. Le calendrier demeure utile pour structurer un token, mais ne suffit pas à prévoir le token entier autour des annonces. Le premier scénario « connu » utilise le vrai statut et non le calendrier publié ; une réalisation testable devrait reconstruire les horaires vérifiés et les reports à partir d'informations disponibles strictement à l'origine. Petit échantillon, pas de test directionnel BTC, aucun ajustement ni accès à la réserve. Deux sorties identiques.

Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_announcement_oracle.py experiments-local/worldhour928/first/private.npz experiments-local/worldtoken839/first/private.npz`.
