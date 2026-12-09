# H1-799 TREEEDIT · Une voix commune impose des corrections, sans mieux prédire

Forcer corps et mèches à partager une direction sur chaque branche change le signe préféré à la racine (ou sa neutralité) sur **19,23 %** des fenêtres et coûte strictement plus dans **89,69 %**. Malgré cette différence de structure, **55,601 %** de précision équilibrée contre **55,714 %** CUT, et seulement **19 décisions différentes** des arbres séparés. Aucune valeur prédictive démontrée pour la contrainte de voix commune.

| Décodeur | H+1 | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Arbre à voix commune | 55,601 % | 0,245624 | 190 / 241 |
| Arbres séparés sauf la racine | 55,608 % | 0,245624 | 188 / 236 |
| Voix commune, mèches décalées | 55,599 % | 0,245626 | 190 / 242 |
| Marges seules | 55,603 % | 0,245625 | 188 / 238 |

Delta vs CUT **−0,113 point**, IC95 % mensuel **−0,199 à −0,028 point** sur ce lot exploratoire. Écart vs marges −0,002 point avec intervalle recouvrant zéro. Les coûts à racine positive ou négative restent égaux dans 22,00 % des fenêtres pour l'arbre commun, et 23,49 % pour les arbres séparés. Le programme conserve ces égalités, sans fabriquer de direction. Cas synthétique : corps tous positifs et mèches toutes négatives donnent un coût commun 31 et un coût séparé 3 à chaque racine (un désaccord à la racine plus deux changements de branches) ; la contrainte n'est pas une simple reparamétrisation.

Bougies clôturées, fin deux heures avant l'origine ; 43 800 origines, 43 056 ajustées, 20 h d'embargo. Invariance de préfixe et échelle, coût partagé jamais inférieur au coût séparé. Réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/treeedit_h1_799.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/treeedit_h1_799.py exotic799/a`.
