# BTC H+1 : les creux et sommets persistants ne battent pas CUT

Le token mesure combien de creux ou de sommets survivent quand on parcourt tous les niveaux de prix d’une trajectoire minute. Sur le contrôle synthétique, il distingue deux ordres des mêmes prix. Sur le BTC, il améliore légèrement les deux versions de contrôle, pas le repère.

| Même lot de 17 520 heures, 2020–21 | Précision équilibrée |
|---|---:|
| CUT | **55,308 %** |
| Forme de base seule | 54,995 % |
| Forme + extrema sur ordre permuté | 54,997 % |
| Forme + extrema dans l’ordre réel | 55,068 % |

Dans l’ordre réel : 171 erreurs corrigées, 216 ajoutées. Sous CUT chaque année, Brier 0,246286 contre 0,246232. La petite différence face aux deux témoins ne valide donc ni le gain directionnel, ni une meilleure calibration. Pas de nouvelle tentative sur ce même token par simple réglage des seuils.

Le [protocole](PROTOCOL.md) a été gelé avant calcul. 26 277 origines d'apprentissage, même repère. Deux sorties identiques (SHA-256 1b97b94f98c5e9ce96080079d95bc5f97122e39e7698769fc035f34a567d506c). [Code](run.py), [métriques](metrics.json), commande `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <répertoire-privé-du-panel>`. La réserve reste fermée.
