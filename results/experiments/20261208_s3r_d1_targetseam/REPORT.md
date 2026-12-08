# D1-402 TARGETSEAM — l'ouverture change peu de labels quotidiens
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/targetseam_d1.py) · [Agrégats](metrics.json)

Sur les 1 826 jours du test quotidien précédent, **5 jours (0,27 %)** changent de signe quand on passe de clôture→clôture à ouverture→clôture. Trois corps haussiers ne sont pas des hausses clôture→clôture, et deux cas font l'inverse. Aucun des deux labels n'a d'égalité sur cette cohorte, bien que l'ouverture soit égale à la clôture précédente 285 fois.

Les cinq désaccords ont un mouvement médian clôture→clôture de 13,47 points de base, contre 192,46 ailleurs. L'écart d'ouverture médian est de 24,24 points de base sur ces cinq jours, contre 2,57 lorsque les signes coïncident. Un classifieur qui connaîtrait le signe auxiliaire à la perfection ferait 99,72 % d'exactitude équilibrée sur la cible quotidienne en le réutilisant tel quel : c'est un diagnostic calculé après coup, **pas** un modèle ni un plafond universel.

L'écart de définition explique peu de changements d'étiquette à J+1 sur cette cohorte. Il n'explique pas à lui seul un écart de plusieurs points entre deux modèles ; ne pas extrapoler à d'autres horizons, plateformes ou seuils. Les résultats TRAME restent calculés sur la cible officielle. Aucun fit, réserve 2022–26 fermée.

Rejouer `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/targetseam_d1.py`. Fixture avec écart d'ouverture vérifiée, étiquettes officielles reproduites à l'identique, agrégat reproduit ; SHA-256 `5ed694230cd4f7ebbf91a7c7db01ff41516cb8b8a094ff709ef87c359463272b`.
