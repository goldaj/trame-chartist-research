# VALID · Deux seuils locaux ferment rarement sur BTC

Le seuil d’amplitude global échoue dans **43 419/43 800** fenêtres horaires et **1 814/1 826** quotidiennes. Exiger deux seuils locaux valides (d’après l’orientation des mèches) donne seulement **1 100** et **42** coupes. L’inversion stricte n’en garde que **235** et **5**. Remplacer le contexte par la parité des positions change 2 176 premières coupes H+1 et 79 J+1. Ce résultat sépare le mécanisme de l’échec global, presque automatique ; il ne valide pas son pouvoir prédictif.

Rejouer : `PYTHONPATH=. python research/trame_parallel/valid_dialect_market.py`. Deux sorties identiques. Réserve fermée, aucun prix, cas ou résultat de direction.
