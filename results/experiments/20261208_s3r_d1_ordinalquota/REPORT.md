# D1-479 ORDINALQUOTA

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/ordinalquota_d1.py). Le quatrième type ordinal distinct déclenche la coupe, avec plafond de 12 heures. À ordre différent de mêmes valeurs, la fixture coupe à 6 ou 12 ; changer les valeurs apparues après le déclenchement laisse la coupe à 6. Changer une observation postérieure à la fenêtre laisse le token entier intact. Le témoin fixe coupe en huit ; le témoin tourné utilise les douze premiers niveaux déjà connus à l'origine, sans prétendre être un découpage en streaming.

1 826 jours, 1 706 ajustés. Coupe avant le plafond sur 1 625 (95,3 %), 1 316 limites distinctes du témoin tourné (77,1 %), 81 décisions différentes de ce témoin et 57 des marges. La flexibilité du découpage ne suffit pas à prévoir le lendemain.

Précision équilibrée **53,885 %**, coupe fixe 54,004 %, rotation 53,529 %, marges 54,436 %, TWIN 54,521 %. Delta TWIN −0,635 point, IC95 % par mois [−1,874 ; +0,624]. Brier 0,247684 contre 0,247736 TWIN, écart descriptif seulement. Pas de gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ordinalquota_d1 daily479/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
