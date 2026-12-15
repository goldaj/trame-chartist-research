# D1 — Sur 2015–16, le contexte d’amplitude aide en moyenne mais pas avec certitude

Sur 731 clôtures quotidiennes exactes et 345 journées de calibration en 2014, le Brier moyen passe de **0,18978** sans contexte à **0,18732** avec le compte des fortes amplitudes, ou **0,18682** avec une majorité simple. Les IC des gains contiennent zéro : [−0,00074 ; +0,00609] et [−0,00059 ; +0,00698]. La log-loss se dégrade pour les deux versions contextuelles.

Cette période ancienne ne reproduit donc pas au niveau quotidien le résultat plus net du [rejeu horaire des mêmes années](../20261215_h1_amplitude_marginal_early_transfer/REPORT.md). Les informations disponibles et le nombre de cibles diffèrent fortement malgré les dates communes. Tous les jours testés ont leur contexte, aucun cours interpolé, et aucun sens utilisé. Pas de conclusion en réserve ou en production. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
