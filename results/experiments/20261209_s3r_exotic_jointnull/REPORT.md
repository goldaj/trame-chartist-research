# H1-792 JOINTNULL · Le meilleur des quinze n'est pas une percée

Deux variantes principales sur quinze dépassent CUT en brut dans cette tranche ; la meilleure ne gagne que **0,011 point** de précision équilibrée. Dans la simulation avec fluctuations communes par mois, un meilleur résultat au moins aussi haut apparaît dans **94,8 %** des tirages ; le 95e centile du meilleur écart simulé est **+0,236 point**, environ **21 fois** l'écart réellement observé. Ce n'est pas un seuil universel ou la probabilité qu'un modèle prédise moins bien ; c'est une référence pour ce lot.

| Référence simulée | Blocs | 95e centile du maximum | Fréquence d'un maximum ≥ observé |
|---|---:|---:|---:|
| Tirages communs aux 15 candidats | 60 mois | +0,236 pt | 94,8 % |
| Même méthode, trimestres UTC | 20 | +0,239 pt | 97,3 % |
| Candidats artificiellement indépendants | 60 mois | +0,245 pt | 99,9 % |

Le nombre moyen de variantes au-dessus de CUT sous le témoin mensuel est de 7,5 ; les deux observées appartiennent à deux lots disjoints de la **même** famille TIC, pas à deux découvertes indépendantes. La meilleure est H1-778 (+0,0111 point) ; H1-782 suit (+0,0046 point). Les 15 variantes `cross` sont alignées sur les mêmes 43 800 origines, labels, seuils et prédictions CUT (55,714 % retrouvé). 777, 781, 790 n'ont pas d'archive de prévisions au chemin convenu ; 784 a une archive, mais pas les champs de la comparaison. L'audit ne porte ni sur les variantes secondaires, ni sur tous les essais passés.

Méthode : compter le delta de bonnes directions avec rappel équilibré par classe pour chaque mois, centrer en proportion de sa masse, tirer 10 000 signes ±1 par bloc, prendre le maximum commun ou indépendamment par colonne. Copier une même colonne plusieurs fois donne exactement le maximum d'une seule colonne lorsque les tirages sont communs. Cela conserve la co-variation au sein des blocs mais suppose une référence symétrique ; les mois et les essais ne constituent pas une validation externe. Aucun calibrage de sélection ni nouvel entraînement, pas de réserve 2022–26.

[Protocole](PROTOCOL.md) · [Deltas, exclusions et empreintes](metrics.json) · [Script](../../../research/token_grammar/jointnull_h1_792.py). Depuis le corpus privé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/jointnull_h1_792.py exotic792/a.json`. Deux sorties identiques ; aucun résultat individuel publié.
