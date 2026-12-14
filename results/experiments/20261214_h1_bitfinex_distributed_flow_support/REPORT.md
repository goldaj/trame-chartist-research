# H1 · Le conflit nombre/volume survit au retrait d’un échange dans 164 fenêtres

Sur le **point 360**, 258 fenêtres réglées d'avance et 179 066 échanges sont vérifiés. **216** fenêtres contiennent un conflit brut aux fins des groupes d’horodatage ; **164**, **124** et **98** en contiennent un qui résiste respectivement à 1, 2 et 3 retraits quelconques. Pour un retrait, 143 premières confirmations arrivent après le premier conflit brut et 21 en inversent le signe. En fin de fenêtre il ne reste que 50 conflits validés à un retrait ; les écarts entre premier et terminal incluent beaucoup de retours à zéro, pas autant de changements de direction.

Le nombre et la taille des exécutions donnent ainsi un objet différent d’un simple cumul de volume, sans **aucune** lecture de cible, ajustement ou conclusion prédictive. Les 164 cas sont 50/44/70 par année ; ne pas assimiler exécutions ou millisecondes à autant d’observations indépendantes. Le contrôle utilise les dates d’exécution, sans dater leur réception, et ne modifie ni les seuils de collecte ni le panneau. Le miroir complet et les SHA des bruts lus sont contrôlés.

`python run.py MANIFEST.json CACHE_DIR` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
