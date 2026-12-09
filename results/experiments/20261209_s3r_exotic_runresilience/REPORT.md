# H1-879 · RUNRESILIENCE

Fermer au moment où la direction cumulée devient insensible au retrait de **n’importe quelle paire de bougies adjacentes**, alors qu’elle ne l’était pas à la barre précédente. Le passage se produit sur **37 069 heures sur 43 800 (84,6 %)** en M1. La direction est **55,715 % contre 55,714 % CUT**, soit +0,001 point (IC blocs mois [−0,064 ; +0,072], 213 décisions modifiées).

| Coupe | Émissions | Médiane après début | Direction, TRAIN long |
|---|---:|---:|---:|
| Devient robuste à deux barres M1 | 37 069 | 9 min | 55,715 % |
| Devient robuste à une barre M1 | 36 147 | 9 min | 55,724 % |
| Déjà robuste, sans exiger la transition | 41 936 | 6 min | 55,658 % |
| Devient robuste à deux barres M5 | 9 855 | 25 min | 55,702 % |
| CUT | — | — | 55,714 % |

La coupe stricte ne bat pas le retrait d’une seule barre ni CUT. En moyenne, le premier état robuste n’est pas le même événement que l’acquisition de la robustesse ; l’écart descriptif contre ce témoin est +0,057 point, mais n’est pas établi après le contrôle simultané. Le TRAIN long fait passer les clauses de 13 374 à 25 584 et le score de 55,652 % à 55,715 %, sans gain établi (IC de l’écart [−0,032 ; +0,161]). Brier 0,245638 contre 0,245642 ; pas de conclusion financière.

[Protocole](PROTOCOL.md) prépublié (`81298d8cca13e4f5759836187a26f71186936aff`), [code et fixtures](../../../research/token_grammar/runresilience_h1_879.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`34ee97a0f6065d5a6d75a11d0fa5c9d43b63fff57e22fa1bf75a7a2707c007d3`) et des sorties privées (`1d70ce2f3810be70a181136f37710994089af031a7ae61dd9742d0bf5afc9ef6`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.runresilience_h1_879 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
