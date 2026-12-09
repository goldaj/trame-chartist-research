# D1-800 · GOLDRECORDSPLIT

**L’unité de compte déplace des records sans nécessairement inverser les rendements, mais pas de gain de direction.** Dans un fragment de douze heures, les deux lectures partagent un record pour les rendements du même signe ; la première bougie de même signe qui le bat en USDT mais pas en PAXG, ou l’inverse, émet un token. BTC/PAXG est le quotient des deux paires Binance USDT, pas une paire négociée directement. Tous les contrôles exigent les mêmes clôtures d'heure et des volumes positifs ; ni report d’une ancienne clôture ni historique synthétique avant la paire.

473 jours ont l'intégralité des données, 285 ont une fermeture, dont 215 où le modèle peut être ajusté sans utiliser l'avenir. Médiane : six heures depuis l'ouverture du fragment. Le témoin PAXG retardé de sept jours ferme 268 fois, dont 206 utilisables.

| Variante | Sur les 1 826 jours, repli TWIN | Sur 141 jours avec émission et ajustement pour tous |
|---|---:|---:|
| TWIN gelé | 54,521 % | 49,939 % |
| PAXG réel, frontière et marges | 54,241 % | 50,162 % |
| PAXG retardé de 7 jours | 54,241 % | 49,281 % |
| Frontière PAXG, mais marge USD dupliquée | 54,360 % | 50,820 % |
| Nouveau record USD seul | 53,504 % | 47,966 % |

La variante PAXG réelle change 21 décisions et perd 0,280 point contre TWIN sur l'ensemble (IC 95 % par mois [−0,828 ; +0,145]). À dates exactement communes (141), son écart à TWIN est de +0,223 point (IC [−3,323 ; +2,941]) avec Brier légèrement moins bon, et la marge PAXG ne bat pas le même découpage sans cette marge. Les 215 dates propres au candidat sont aussi documentées : 52,051 % vs TWIN 54,371 % sur ce support. Pas d'avantage de direction établi. Cette analyse ne teste pas l’or physique, et les 473 jours ne sont pas un historique long indépendant.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/goldrecordsplit_d1_800.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques à l'octet pour agrégats et archive privée ; fixtures de symétrie, de préfixe et d'échelle. Réserve 2022–26 fermée. Depuis la racine avec les entrées épinglées :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldrecordsplit_d1_800.py /tmp/trame-goldrecordsplit
```
