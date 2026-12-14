# GBP/USD · Fenêtres BoE toutes couvertes, mais midi n’est pas toujours le bon repère

[Protocole](PROTOCOL.md) · [Collecte](pull.py) · [Code](check.py) · [Couverture et empreintes](metrics.json). Deux archives [HistData M1 bid](https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/gbpusd/2020), EST fixe converti en UTC ; 60 doublons exacts retirés de chaque année, aucun conflit. L’horloge de l’événement vient du [classeur UKMPD pré-2022](../20261214_world_ukmpd_event_clock/REPORT.md), sans lecture de ses valeurs de surprises.

| Année | Minutes distinctes | H1 strictement pleines / heures avec au moins une minute | Fenêtres MPC / conférence sans trou |
|---|---:|---:|---:|
| 2020 | 372 997 | 6 022 / 6 229 | 6 / 4 |
| 2021 | 370 338 | 5 321 / 6 219 | 8 / 4 |

Les 22 fenêtres standards inspectées sont complètes, **sur 17 dates distinctes** (5 dates comportent les deux types). En 2021 on ne perd que 0,7 % des minutes annuelles par rapport à 2020, mais **11,6 % des heures entièrement couvertes** : le nombre de bougies seul est un mauvais critère. Le 19 mars 2020, la fenêtre centrée sur midi Londres est complète comme la vraie fenêtre, mais décalée de **153 minutes**. Une jointure à horaire constant passerait donc un simple test de trous et prendrait la mauvaise cotation.

Cela qualifie la **présence des minutes de bid sur le fournisseur**, pas la première réception, le spread, la réplique exacte de Refinitiv, une causalité de marché ou la prévisibilité. Ne pas annoncer 22 dates indépendantes ; conserver les cas MPC absents d’UKMPD comme absents et distinguer l’heure de décision de la conférence. Aucun cours, surprise, fit, score ou réserve ouverte. `python check.py DOSSIER_DES_ZIP UKMPD_XLSX`.
