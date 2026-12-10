# H1-1044 — bifurcation dans l’arbre des proportions

**55,701 %** sur 43 800 origines contre **55,714 % CUT**, **55,678 %** pour les quartiles et **55,617 %** pour le seuil de 1/2 simple. IC mensuel de la différence contre CUT [−0,059 ; +0,033] point. Le découpage rationnel ferme **16 858** fois contre 2 408 pour les quartiles ; seulement 1 719 fermetures communes. L’écart brut entre ces deux règles ne peut pas être imputé uniquement à leur finesse puisque leur couverture diffère. Ajouter 2012 abaisse le candidat à 55,684 % ; TRAIN court 55,672 %.

Deux fenêtres invalides conservent CUT. Aucun gain robuste. [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/9ce2c7f9d7b609a085e32b4c34734c38a51f5767), [preuve constructive](../20261210_gram_rational_branch/REPORT.md), deux passes identiques. Réserve fermée. Commande : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/rational_h1_1044.py /tmp/trame-h1044`.
