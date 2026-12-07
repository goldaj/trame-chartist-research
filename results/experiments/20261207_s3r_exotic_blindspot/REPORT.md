# H1-201 BLINDSPOT : la mémoire des erreurs ne bat pas la référence

**55,626 %** contre **55,714 %** (−0,088 point, intervalle apparié [−0,225 ; +0,061] point). Conditionner par côté seul donne 55,638 %, reculer la fenêtre d'une semaine donne 55,609 %. Brier du candidat 0,245623 contre 0,245642 ; pas de gain directionnel ni d'attribution à la combinaison côté/marge.

43 800 origines, dont 43 126 avec une fenêtre complète et 42 047 ajustables. 1 114 décisions changent (2,54 % de masse équilibrée), sans quoi même le cas favorable serait borné à 58,26 %. Seuls 13 des 58 mois ajustables battent CUT. Le diagnostic ne teste pas toutes les façons d'anticiper une erreur ; il exclut les réponses non encore disponibles et ne sélectionne aucun autre modèle.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_201_BLINDSPOT.md) · [Code](../../../research/s3r_exotic/blindspot.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.blindspot --out exotic201`. Réserves 2022–26 intactes.