# D1-482 SPANCOHORT

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/spancohort_d1.py). Quatre blocs de quatre heures ; arc d'un bloc vers un autre si sa fourchette contient la médiane de l'autre. Le token encode l’ordre des arcs et des chaînes, sans prétendre à un effet causal. Le témoin échange les deux blocs centraux, conserve les mêmes arcs avant réétiquetage temporel. La fixture contrôle cette distinction ; changer une observation après coupure ne modifie pas le token.

1 826 jours, 1 706 ajustés. Au moins une chaîne chronologique dans 1 207 fenêtres (70,8 %), densité de chaînes différente dans 611 après échange. Le témoin change 821 mots, mais 39 décisions ; 65 décisions contre les marges.

Précision équilibrée **53,893 %**, échange 53,698 %, marges 53,571 %, TWIN **54,521 %**. Delta TWIN −0,627 point, IC95 % par mois [−1,917 ; +0,663]. Brier 0,247930 contre 0,247736 TWIN. Aucun gain établi sur les témoins, ni sur TWIN.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.spancohort_d1 daily482/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
