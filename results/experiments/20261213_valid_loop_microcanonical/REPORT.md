# VALID · Boucles ternaires : presque autant de fermetures sans l’ordre

8 758 origines appariées sur le lot 2021. Contrôle : toutes les permutations des six lettres intérieures d’un mot de huit, conditionnées aux deux extrémités et à l’histogramme. 6 561 mots synthétiques, 252 classes. Les nombres décimaux sont des espérances exactes avant arrondi, pas des observations.

| Frontière | Fermetures observées / attendues | Erreurs CUT observées / attendues | Taux d’erreur sur activations, observé / attendu |
|---|---:|---:|---:|
| Ajout virtuel du retour | 1 162 / 1 169,61 | 510 / 513,12 | 43,89 % / 43,87 % |
| Retour réel à l’ancre | 539 / 544,69 | 232 / 235,47 | 43,04 % / 43,23 % |
| Retour réel local | 679 / 682,76 | 294 / 297,65 | 43,30 % / 43,60 % |

Taux brut d’erreur CUT 46,17 % sur masque valide (non équilibré, distinct du score directionnel). Pour L, l'ordre observé fournit 3,65 erreurs accessibles **de moins** que l’espérance du témoin au même contenu, et la proportion d'erreurs parmi ses fermetures n'est pas plus haute. Cela ne démontre ni l'absence de signal dans les positions/signes/certificats, ni l'équivalence statistique ; aucun modèle ni test de significativité n'a été exécuté. Combiné au [plafond de couverture H+1](../20261213_h1_ternary_observed_loop_support/REPORT.md), ce résultat ne justifie pas une nouvelle recherche de seuil sur ces fermetures.

[Préenregistrement](PROTOCOL.md) · [Code](coverage.py). Depuis le cache de recherche : `OPENBLAS_NUM_THREADS=1 python coverage.py`. Deux sorties identiques, aucun prix ni prévision par origine publié, pas de réserve.
