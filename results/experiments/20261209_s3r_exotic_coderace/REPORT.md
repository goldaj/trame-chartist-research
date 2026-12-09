# H1-880 · CODERACE

Comparer deux façons de coder les mêmes signes de corps, l’une conditionnée par le corps précédent et l’autre par la mèche précédente. Créer une frontière lorsque le code qui économisait au moins un bit en coûte ensuite au moins un de plus. Cela ferme **11 277 heures sur 43 800 (25,7 %)** en M1. Les 257 décisions modifiées aboutissent à **55,717 % contre 55,714 % CUT**, soit +0,003 point (IC blocs mois [−0,075 ; +0,080]).

| Coupe M1 | Émissions | Médiane après début | Direction, TRAIN long |
|---|---:|---:|---:|
| Inversion du code gagnant | 11 277 | 22 min | 55,717 % |
| Première avance de codage | 42 035 | 11 min | 55,670 % |
| Inversion, mèche retardée d’une bougie | 11 461 | 21 min | 55,713 % |
| CUT | — | — | 55,714 % |

À la coupe, le code gagnant demande une médiane de 1,465 bit par lettre ; ce coût déjà observé ne prédit pas la direction. Le passage de 2 758 à 5 703 clauses TRAIN en remontant jusqu’à 2013 n’apporte pas de gain établi sur 2015–16 (écart +0,036 point, IC [−0,055 ; +0,122]). Le témoin M5 ne peut pas émettre : avec six bougies au maximum il ne peut coder huit lettres. Cela n’est pas une preuve d’infériorité de l’agrégation M5.

[Protocole](PROTOCOL.md) prépublié (`dcbb355afb7d74c1a72e88d2b58e5fe54d2b67bb`), [code et fixtures](../../../research/token_grammar/coderace_h1_880.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`d6ae468661ea92baea6929e80818e6d729cf8aeab138098a603a85736ca64944`) et des sorties privées (`f573e8abcb5cf17e7216be4d19fdeb4294d5784b9ef75048c0393d33a0580153`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.coderace_h1_880 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
