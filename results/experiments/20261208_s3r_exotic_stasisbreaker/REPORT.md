# H1-569 STASISBREAKER

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/stasisbreaker_h1.py). Le premier triplé de bougies à corps relatif du même côté du seuil déclenche une frontière ; si rien ne survient, borne à huit et statut non déclenché. La fixture vérifie le déclenchement irréversible et le statut non déclenché, une modification postérieure à la fenêtre est sans effet. Témoins coupe fixe et ordre tourné du décideur uniquement ; les vrais corps sont toujours lus du vrai côté de la coupe choisie.

43 800 origines, 43 056 ajustées. Frontière déclenchée dans **33 826 (78,6 %)** ; rotation change **30 123** frontières, **31 158** mots et **465 décisions**. Précision équilibrée **55,688 %**, fixe 55,627 %, rotation 55,700 %, marges 55,678 %, CUT **55,714 %**. Delta CUT −0,026 point, IC95 % par mois [−0,130 ; +0,077]. L’écart de +0,061 point contre la coupe fixe n’est pas établi non plus. Brier 0,245637 contre 0,245625 fixe et 0,245642 CUT.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.stasisbreaker_h1 exotic569/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
