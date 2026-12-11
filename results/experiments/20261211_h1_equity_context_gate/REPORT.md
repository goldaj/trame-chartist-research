# H+1 · Les actions en contexte ne changent aucune décision CUT

Sur **17 395 heures appariées** en 2019–2021, les quatre tables et CUT donnent les **mêmes décisions** et la même précision équilibrée **56,088 %**. Le résultat ne mesure pas un gain par rapport à la référence totale : **56,088 % est le score de CUT sur ce sous-ensemble** (55,964 % sur la même période sans restriction de support).

La table basée sur CUT seul, la table avec le S&P 500, la table avec S&P et excès de rendement de NVIDIA et la relation retardée comportent respectivement **4, 8, 16 et 16 cellules admissibles** en TRAIN. Ce n'est pas un défaut de couverture : sur **11 385 heures TRAIN**, les cellules dépassent le minimum prévu, mais leur fréquence n'inverse pas la classe décidée par CUT. **757 sessions sources** alimentent les heures du test. Le délai de disponibilité reste hypothétique (06 h UTC le lendemain).

Deux rejeux exacts, inversion des réponses MONITOR sans changement des décisions, aucune retouche. Le [vote directionnel forcé](../20261211_h1_nvda_bridge_world/REPORT.md) détériorait CUT ; ce contexte binaire ne le corrige pas. Ne pas augmenter le nombre de cellules sur les mêmes lots simplement pour provoquer des décisions. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).
