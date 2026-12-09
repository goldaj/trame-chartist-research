# H1-734 · GAPDIALOGUE — aligner corps et mèches en autorisant les sauts

**Pas de gain établi.** 55,620 % de précision équilibrée contre 55,714 % pour CUT (43 800 origines). L'écart de −0,094 point a un intervalle par mois de [−0,260 ; +0,063] point. Sur les décisions changées : 628 corrections et 674 dégradations. Brier 0,245560 contre 0,245642 ; le témoin synchrone est légèrement meilleur sur ce critère (0,245559).

| Lecture | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Correspondance avec sauts | 55,620 % |
| Correspondance synchrone | 55,617 % |
| Mèches inversées | 55,613 % |
| Marges seules | 55,618 % |

Le test artificiel distingue deux séquences ayant zéro correspondance synchrone. En réel, les deux nouveaux descripteurs changent sur 25 880 des 43 056 lignes ajustées si l'on inverse les mèches ; pourtant le contraste de précision face à ce témoin n'est que de +0,007 point. Les répétitions consécutives du même signe, en ignorant les neutres, sont fusionnées pour le second champ. Aucune clôture postérieure à t−2 n'entre dans ce calcul. Les 744 lignes sans fenêtre d'ajustement admissible conservent CUT.

[Protocole](PROTOCOL.md) avant calcul, [agrégats et empreintes](metrics.json), [outil](../../../research/token_grammar/gapdialogue_h1.py). Deux exécutions identiques octet pour octet, agrégats et prédictions privées. Commande depuis le poste préparé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gapdialogue_h1.py exotic734/a`. Réserve 2022–26 non consultée.
