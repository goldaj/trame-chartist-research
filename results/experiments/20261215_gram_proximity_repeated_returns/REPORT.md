# Un séjour dans une bande n’est pas une série de retours

Banc de 15 625 chemins et 729 perturbations par chemin. L’automate réarme le retour seulement après une nouvelle sortie ; ses ensembles de comptes coïncident avec l’énumération pour chacun des deux seuils.

| Sortie | Compte certain | Plus d’un retour possible | Comptage naïf trop élevé, sans bruit |
|---|---:|---:|---:|
| ±1 | 2 383 | 9 196 | 4 908 |
| ±2 | 5 021 | 3 470 | 1 444 |

Aucun chemin ne garantit plus d’un retour. Lorsque le bruit peut déplacer la première sortie ou prolonger le séjour intérieur, compter chaque observation intérieure après la première sortie surestime le nombre pour au moins une perturbation dans 11 056 puis 8 176 chemins. Le bit de réarmement empêche ce double comptage ; il mesure un événement distinct d’un taux d’occupation de la bande. Aucun résultat de marché.
