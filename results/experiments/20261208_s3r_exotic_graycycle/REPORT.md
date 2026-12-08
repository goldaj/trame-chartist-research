# H1-571 GRAYCYCLE

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/graycycle_h1.py). Corps et mèche dominante forment quatre lettres. Le token compte les passages autour d'un cercle (un seul signe change), ceux en sens inverse, et les sauts où les deux signes changent. La rotation intérieure conserve lettres et ancres. La fixture fait parcourir le même cercle en sens inverse, la mutation ultérieure ne change pas la lecture.

43 800 origines, 43 056 ajustées. Flux non nul dans 36 770 ; 39 737 tokens et 146 décisions différents par rapport à la rotation ; 123 décisions contre les seules fréquences et la dernière lettre. Précision équilibrée **55,629 %**, rotation 55,625 %, marges 55,631 %, CUT **55,714 %**. Delta CUT −0,085 point, IC95 % par mois [−0,204 ; +0,033]. Brier nominal 0,245592 contre 0,245642 CUT, mais marges à 0,245584. Aucun gain du flux orienté établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.graycycle_h1 exotic571/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
