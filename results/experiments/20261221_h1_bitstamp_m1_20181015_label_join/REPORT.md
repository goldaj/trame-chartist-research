# Les sept labels du lot minute rejoignent la référence d’octobre 2018
 
[Protocole avant test](PROTOCOL.md) · [Code](check.py) · [Agrégats](aggregate.json).
 
Les trois fichiers locaux correspondent aux empreintes publiées. Pour le 15 octobre 00:00–08:00 UTC, concordance de **8/8 OHLCV horaires** avec l’archive complète d’octobre, de **8/8 clôtures** entre la minute et cette archive, et de **7/7 signes directionnels** entre clôtures consécutives, origines de 01 h à 07 h. Le témoin décalé d’une heure donne **1/6** accords appariés.
 
Le [contrôle T4](../20261219_h1_bitstamp_2018_q4_gate/REPORT.md) avait retrouvé les 744 labels d’octobre dans la banque gelée. Le lien avec la banque est donc **transitif** par le fichier horaire exact ; pas de nouvelle lecture de la banque. Deux relectures `python check.py DOSSIER_RACINE` reproduisent les mêmes compteurs, sans requête réseau. Pas de preuve de diffusion historique. Ce contrôle établit un raccord, pas la qualité d’une prévision, et sept origines ne suffisent pas pour un backtest directionnel. Réserve fermée.
