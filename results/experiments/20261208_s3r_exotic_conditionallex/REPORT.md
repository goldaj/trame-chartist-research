# H1-535 CONDITIONALLEX

Le lexique applique une correction par mot de quatre signes ; il se replie vers les deux derniers, puis le dernier signe, quand les observations manquent. Sur 43 056 fenêtres ajustées, tous les mots de test étaient déjà connus de TRAIN. Les deux lettres plus anciennes changent 1 898 décisions contre le suffixe seul ; tourner les trois premières en change 107. La fixture de parité démontre que le lexique peut séparer des cas qu'un modèle additif ne sépare pas, pas que cette situation est prédictive pour BTC.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Lexique de quatre lettres | 55,649 % | 0,245555 |
| Trois premières lettres tournées | 55,660 % | 0,245551 |
| Lexique limité à deux lettres | 55,601 % | 0,245568 |
| Ridge additif, mêmes lettres | 55,617 % | 0,245533 |
| CUT | 55,714 % | 0,245642 |

Écart réel−CUT −0,065 point, IC95 apparié par mois [−0,246 ; +0,107]. Réel−rotation −0,011 [−0,055 ; +0,030]. La rotation est inversible et préserve tout le mot : elle isole l'ordre utilisé pour le repli, pas toute la signification temporelle. Aucun gain directionnel établi.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/conditionallex_h1.py). Plis mensuels, seuil et repli CUT conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/conditionallex_h1.py exotic535/a` ; répéter avec `exotic535/b`.
