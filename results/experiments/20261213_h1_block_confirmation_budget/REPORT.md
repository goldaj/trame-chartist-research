# H+1 · Combien d’heures pour confirmer 60 % ?

Sur CUT **55,714 % / 43 800 h**, les fluctuations entre blocs correspondent à **1,19 ×** la variance d'heures indépendantes avec des semaines, et **2,16 ×** avec des blocs de 28 jours (258/64 blocs complets ; exclure les blocs recouvrant le trou ou les bords). Les heures supplémentaires d'une même période ne sont pas autant de preuves indépendantes.

| BA réellement atteinte, hypothèse uniquement | Durée pour 80 % de puissance modèle normal, blocs 7 j | Blocs 28 j |
|---|---:|---:|
| 60,5 % | 3 031 j | 5 488 j |
| 61 % | 763 j | 1 372 j |
| 62 % | 196 j | 364 j |
| 63 % | 91 j | 168 j |

Ces chiffres supposent la même variance que CUT, des blocs indépendants et une moyenne stable. Un plancher prudent de 20 blocs remonte par exemple **364 → 560 j** pour l’hypothèse 62 % à 28 j/bloc. Si l’écart type réel est 1,5 fois celui de CUT, 62 % requiert **427 / 784 j** avant ce plancher. Sur seulement 84 j, le seuil nominal de passage serait **61,99 / 62,67 %** selon les tailles de bloc (illustration normale, pas une borne fiable avec trois blocs). Les scénarios ne datent pas un futur succès ; les changements de régime et la variance du prochain modèle restent inconnus. La formule tient compte de la sensibilité et de la spécificité par leur influence centrée et ne convertit pas un score local en validation.

Préenregistrer durée, blocs et critère avant de lire les réponses ; ne pas essayer des tailles jusqu'à obtenir une borne favorable. Aucune réserve ouverte, aucun nouveau modèle ajusté. Deux sorties identiques. `OPENBLAS_NUM_THREADS=1 python run.py archive_cut.npz`. [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).