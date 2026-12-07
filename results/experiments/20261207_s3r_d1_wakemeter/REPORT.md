# D1-285 WAKEMETER — la mémoire des erreurs réellement observées

[Protocole](../../../research/s3r_d1/PROTOCOL_285_WAKEMETER.md) · [Code](../../../research/token_grammar/wakemeter_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines, **54,029 %** contre **54,521 % TWIN**, 54,512 % pour la version sans signe et 54,021 % pour le témoin retardé. 47 décisions différentes ; écart de −0,492 point contre TWIN (IC95 de −1,090 à +0,092). Le témoin sans signe rend le Brier un peu meilleur (0,247619 contre 0,247736) sans gain directionnel. Pas de preuve qu'une correction du biais à court terme apporte ici un signal ; ne pas remplacer TWIN. Aucun prix ou label réservé utilisé.

Les fixtures vérifient le retard, l'embargo de la fenêtre d'observation sur sa propre cible et l'invalidation après une lacune. Deux relectures donnent les mêmes mesures et fichiers privés. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wakemeter_d1 --out out/d1-285`.
