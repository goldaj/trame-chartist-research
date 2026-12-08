# H1-575 MONOTONEEDIT

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/monotoneedit_h1.py). Le token mesure combien de closes il faudrait effacer pour obtenir une sous-suite strictement monotone, avec ou sans contrainte de conserver le dernier. Le témoin contigu interdit les sauts ; le témoin rotation garde les niveaux et les ancres. La fixture contrôle la baisse de longueur malgré les mêmes niveaux et le respect de la coupure.

43 800 origines, 43 056 ajustées. Sur **43 032** fenêtres (99,94 %), au moins une des sous-suites est plus longue que son alternative contiguë. Pourtant **76 décisions** seulement changent. La rotation intérieure modifie 41 608 mots et 71 décisions. Précision équilibrée **55,675 %**, contiguë **55,675 %**, rotation 55,664 %, marges 55,666 %, CUT **55,714 %**. Delta sur CUT −0,039 point, IC95 % par mois [−0,179 ; +0,097]. Brier 0,245545 contre 0,245542 contigu et 0,245642 CUT ; pas de gain directionnel attribuable aux sauts.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.monotoneedit_h1 exotic575/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
