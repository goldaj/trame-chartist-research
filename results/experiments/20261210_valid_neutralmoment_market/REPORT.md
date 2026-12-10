# VALID · Les mouvements neutres déplacent les coupes sur BTC

Le moment robuste coupe **18 528** fenêtres H+1 et **819** J+1, contre 30 530 et 1 285 pour le moment naïf. Les premières frontières diffèrent dans **17 843** et **716** fenêtres, dont des disparitions complètes. Exiger que le cumul conserve lui aussi son signe ramène les fermetures à **11 632** et **500**. Ce sont des comparaisons de couverture et d’ordre des lectures, pas de BTC futur. Le témoin cumul robuste seul ne cherche pas le même conflit et ne remplace pas l’ablation du moment naïf.

Rejouer : `PYTHONPATH=. python research/trame_parallel/valid_neutralmoment_market.py`. Deux sorties identiques. Réserve fermée ; aucun entraînement ni cas par origine publié.
