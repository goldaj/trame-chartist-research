# H1-801 VENUEINVARIANT · Aligner les lectures, pas les prévisions justes

La contrainte forte réduit d'environ **13,7 %** la différence moyenne d'ajustement entre une lecture sur Bitstamp BTC/USD et une lecture sur Binance BTC/USDT, par rapport à la moyenne des vues sans contrainte. Elle ne rend pas les directions plus justes : **56,098 %** face à **56,150 %** pour CUT sur les mêmes 36 640 heures. Écart −0,052 point, IC95 % mensuel **−0,175 à +0,076**.

| Apprentissage (lecture évaluée sur Bitstamp) | H+1 apparié | Brier | Écart d'ajustement entre vues, points |
|---|---:|---:|---:|
| CUT | 56,150 % | 0,245157 | — |
| Moyenne des deux vues, λ=0 | 56,097 % | 0,245092 | 0,1191 |
| Deux vues de poids 1/2, λ=1 | 56,102 % | 0,245093 | 0,1140 |
| Contrainte renforcée, λ=4 | 56,098 % | 0,245096 | 0,1027 |
| Bitstamp seul, normalisation commune | 56,058 % | 0,245096 | 0,1252 |

La direction de la version contrainte diffère 51 fois de la moyenne et 37 fois de l'augmentation. Pas de gain établi sur ces témoins. Sur les 43 800 origines, repli inclus, **55,671 %** vs CUT **55,714 %**. La perte avec λ=1 est l'augmentation par deux vues équipondérées : au plus **1,84×10⁻¹⁶** d'écart de coefficients contre le calcul avec duplication explicite. Le résultat ne compte pas les deux vues comme deux heures indépendantes.

Même heure et même prix-cible Bitstamp, mais devise et place changent conjointement ; réduire l'écart de réponse peut enlever du bruit **ou** une véritable information locale. Une meilleure invariance mesurée ne préjuge donc pas du score. Les 53 lots Binance sont empreintés ; même fenêtre fermée de seize bougies, embargo de vingt heures, réserve 2022–26 intacte. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/venueinvariant_h1_801.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/venueinvariant_h1_801.py exotic801/a`.
