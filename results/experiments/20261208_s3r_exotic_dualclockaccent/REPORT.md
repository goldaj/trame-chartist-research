# H1-567 DUALCLOCKACCENT

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/dualclockaccent_h1.py). Nombre de blocs reçus par un seul observateur et amplitude de prix Bitstamp : chacun est comparé à sa propre médiane des huit heures connues. Le token note accords, désaccords et signe du corps en accord fort. La rotation n'affecte ni les marges, ni la liaison corps–amplitude. Fixture : même distribution, accords différents ; un ajout au-delà de la coupure ne déplace aucun décompte et une hauteur manquante invalide la fenêtre.

11 855 heures couvertes, 10 642 ajustables sur 15 mois ; la rotation modifie 9 243 tokens, les marges seules modifient 43 décisions. Précision équilibrée sur mêmes heures **56,806 %**, rotation 56,892 %, marges 56,798 %, CUT **56,912 %**. Delta CUT −0,106 point, IC95 % par mois [−0,275 ; +0,056]. Sur les 43 800 origines, **55,688 % contre 55,714 % CUT**. Brier sur support 0,244141 contre 0,244151 CUT et 0,244133 rotation, descriptif. Aucun gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.dualclockaccent_h1 --out exotic567/a --cache exotic393/private/tape.csv`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
