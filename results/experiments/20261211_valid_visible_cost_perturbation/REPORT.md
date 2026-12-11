# VALID — Les clôtures pondérées ne résistent pas au coût

Avec les mêmes bougies et les mêmes origines J+1, **les 57 clôtures disparaissent** si l’on ajoute **ou** retire 0,01 au coût des sauts longs. Aucun cas de remplacement. L’horloge du témoin d’égalité se déplace sur 302 origines avec +0,01 et 377 avec −0,01. C’est une sensibilité du découpage, pas un score de prévision. Il vaut mieux écarter l’égalité exacte et tester une marge décidée d’avance, plutôt que réutiliser ces 57 clôtures.

La première exécution a été arrêtée par l’assertion de contrôle après une sentinelle interne trop petite pour l’échelle ×100. La [version corrigée](../../../research/trame_parallel/valid_visible_cost_perturbation_v2.py) ajuste la sentinelle et conserve la borne initiale correspondant au coût 2 sous ±0,01. Deux relectures corrigées concordent et retrouvent exactement les 57 clôtures à perturbation nulle. Aucune cible lue ni modèle ajusté, réserve fermée.
