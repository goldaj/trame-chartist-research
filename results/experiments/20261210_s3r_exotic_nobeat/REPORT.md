# H1-1024 · Rythmes sans pulsation commune

Trois espacements de quatre grandes bougies ont chacun un diviseur non trivial deux à deux, mais aucun commun aux trois. Le minimum 6+10+15 est contrôlé. Dans la fenêtre de 96 heures et au seuil de 75 pb, **aucune des 43 800 origines** ne déclenche la coupe. Le score du bras principal est donc uniquement celui des marginales ; il ne valide pas cette segmentation. La variante est journalisée comme tentative de qualification, sans nouvelle entrée au registre des grammaires actives.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Sans pulsation commune, strict | 0 | 55,727 % | 55,704 % |
| PGCD global seul | 39 304 | 55,752 % | 55,759 % |
| Une seule paire coprime | 11 005 | 55,739 % | 55,673 % |
| Marginales | 0 | 55,727 % | 55,704 % |

Le témoin global dépasse CUT de 0,038 à 0,045 point selon le TRAIN ; c'est un résultat secondaire descriptif, à comparer encore aux alternatives simples à densité et durée identiques, pas une percée. Ne pas rechoisir le seuil de 75 pb sur cette cohorte pour forcer une fermeture. Corpus épinglé, deux exécutions identiques, aucune donnée par cas, réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/nobeat_h1_1024.py /tmp/trame-h1-1024`.
