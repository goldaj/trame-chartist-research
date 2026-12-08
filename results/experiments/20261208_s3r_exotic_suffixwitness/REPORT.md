# H1-562 SUFFIXWITNESS

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/suffixwitness_h1.py). Chaque lettre associe un signe du corps et un signe de mèche dominante. Le suffixe récent le plus long (1 à 4 lettres) attesté dans les huit heures anciennes n’est retenu que si son successeur est lui aussi ancien. Le token contient longueur, fréquence et moyenne des signes de corps des successeurs anciens. Rotation de l'ancien bloc et ablation du champ successeur. La première fixture laissait intact le suffixe sous la rotation ; elle a été corrigée avant lecture du corpus, sans changer l’encodeur. La nouvelle fixture sépare les lectures à histogrammes identiques. La mutation future laisse le token inchangé.

43 800 origines, 43 056 ajustées. Sur celles-ci, 5 649 (13,1 %) sans témoin et 793 (1,8 %) avec quatre lettres attestées. La rotation change 19 463 mots et 496 décisions ; enlever le signe successeur change 190 décisions.

Précision équilibrée **55,669 %**, rotation 55,632 %, longueur/fréquence 55,698 %, marges 55,717 %, CUT 55,714 %. Écart CUT −0,045 point, IC95 % par mois [−0,170 ; +0,078]. Aucun gain établi sur les témoins. Brier 0,245625 contre 0,245642 CUT et 0,245621 sans le signe successeur.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.suffixwitness_h1 exotic562/a`. Deux exécutions identiques octet pour octet (agrégats et sorties privées). Réserve fermée, aucun ordre.
