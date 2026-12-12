# Le rythme des phrases d’options se retrouve sans synchroniser les échéances

[Protocole](PROTOCOL.md) · [Code](check.py) · [Lot hors découverte](../20261212_world_deribit_trades_extension/REPORT.md). Les huit journées nouvelles, chacune un premier jour du mois, produisent 39 phrases sur 192 heures (2 à 7 par jour). Le nombre de phrases reste **dans l’enveloppe descriptive 5–95 % du témoin les huit jours sur huit**. L’enveloppe est prise sur un petit nombre de rotations, pas un intervalle de confiance.

En revanche, la rotation des seuls signes non nuls de la voix longue conserve en moyenne **4,96 des 39 tokens exacts** (12,71 %), au même instant, signe et durée. Le comptage global ne différencie pas le synchronisme ; le placement des frontières diffère, ce qui ne suffit pas à le déclarer informatif pour BTC. Les rotations sont des témoins hors ligne et ne sont jamais proposées comme signal disponible au moment de la décision. Aucun label, score ou mise à jour des compteurs.

Rejeu : `python results/experiments/20261212_gram_option_duet_transfer/check.py results/experiments/20261212_gram_option_expiry_duet/check.py RÉPERTOIRE_DÉCOUVERTE RÉPERTOIRE_HUIT_DATES`.