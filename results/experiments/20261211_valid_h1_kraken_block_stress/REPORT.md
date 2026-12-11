# Kraken H+1 : le verdict de non-promotion tient, pas la significativité négative

Rejeu à prédictions fixes du [pilote Kraken](../20261211_h1_kraken_basis_pilot/REPORT.md), mêmes 2 207 origines. Rééchantillonnage apparié, 4 000 tirages à chacun des quatre blocs, graine commune d'initialisation 20261211. Les quatre intervalles exploratoires à 95 % sur la différence de précision équilibrée incluent zéro : **[−3,48 ; +0,05]** points pour un jour, **[−3,53 ; +0,05]** pour trois jours, **[−3,70 ; +0,08]** pour sept jours, **[−3,27 ; +0,11]** pour quatorze jours. Les intervalles Brier incluent également zéro. La borne juste négative du premier rapport est donc fragile aux choix de simulation ; ne pas la présenter comme preuve forte d'un effet négatif.

En retirant chacun des trois mois à tour de rôle, le point estimé reste sous CUT (−2,55, −1,50 et −1,69 points). **Aucune indication de gain** ; pas de promotion et aucun changement de conclusion opérationnelle. Ce contrôle n'a ajusté ni règle, ni seuil, ni modèle.

Rejouer `python audit.py <run.py du pilote> july aug-dec`, mêmes entrées et masques du pilote, aucun détail par origine publié.
