# VALID · Les paquets à dépassement et l'inventaire donnent les mêmes décisions à J+1

Le rejeu reproduit **56,767 %**, 24 réparations et 20 dégradations pour chacun des deux bras sur les 365 jours 2021. Cette fois l'égalité est vérifiée **jour par jour** : aucune direction différente. Deux jours ont une frontière (et un champ brut) distincte ; 164 jours à même frontière ont des probabilités différentes parce que la pente effective a été ajustée séparément sur TRAIN.

L'avantage Brier de l'inventaire est **0,00012182** sur le lot complet. Les deux dates où la frontière change contribuent **+0,00013315** à l'écart Brier dépassement moins inventaire ; les autres jours contribuent **−0,00001133** et compensent légèrement cet effet. L'écart agrégé ne vient donc pas principalement d'un changement d'échelle du correcteur : il se concentre sur les deux nouvelles dates de l'inventaire, sans changer aucune décision. Rien n'étaye une amélioration générale de calibration ni un gain directionnel attribuable à l'ordre dans ce lot.

Mêmes 363 cibles TRAIN 2020, garde UTC rejouée, réserve intacte. Aucune date, probabilité ni valeur de prix publiée par cas. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
