# J+1 · Vingt et une nouvelles fermetures restent fiables au changement de seuil

Sur les **365 jours 2021** du [pilote de paquets sur trois heures](../20261214_d1_one_pass_packet_market/REPORT.md), la règle à dépassement unique ouvre **26** nouvelles possibilités de fermeture au seuil nominal. **21 (80,8 %)** restent certaines si le seuil commun des deux bras varie de ±10 % autour de la médiane TRAIN. Cette stabilité ne suffit pas pour l'objectif : corriger idéalement les **11 erreurs TWIN** qui s'y trouvent plafonnerait à **58,679 %**, contre **55,698 %** pour TWIN, sur les mêmes jours. Aucun score n'a été ajusté.

Sur la bande complète, le dépassement présente 140 fermetures certaines, 185 absences certaines et 40 dates ambiguës. L'inventaire simple a le même nombre de fermetures certaines et 41 ambiguïtés. Dans ce lot, les deux extrémités de bande suffisent à détecter toutes les ambiguïtés observées, contrairement au [pilote horaire](../20261214_h1_packet_cutoff_uncertainty/REPORT.md) où elles en masquaient 343. Les bandes sont différentes (relative J+1, absolue H+1), donc pas de comparaison directe de robustesse entre horizons.

Le seuil unique est estimé sur le TRAIN 2020, sans étude de paramètres sur 2021. Contrôle UTC local passé, aucune valeur ou sortie par jour redistribuée, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
