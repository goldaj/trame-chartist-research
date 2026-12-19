# Les très gros volumes ne couvrent pas assez d’erreurs J+1
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 730 jours TRAIN, 731 exploratoires appariés, cible Bitstamp BTC/USD exactement égale à la banque TWIN. Seuil fixé à 2,777 fois le volume médian des 28 bougies passées, sans utiliser le jour en cours.

| Filtre | Jours signalés | Erreurs TWIN dans la zone, hausse / non-hausse | Plafond si chaque erreur était réparée |
|---|---:|---:|---:|
| Ratio frais (bougie terminée au moins un jour avant l'origine) | 33 / 731 | 11 / 5 | 58,45 % |
| Même ratio retardé de sept jours | 33 / 731 | 8 / 5 | 58,07 % |

TWIN fait **56,32 %**. Même en connaissant toutes les réponses, et sans dégrader une seule décision, ce filtre précis reste **1,55 point** sous 60 %. Cela écarte la couverture de cette zone *seule* sur cet historique, pas le volume en général. L’avantage de couverture sur le décalage d'une semaine ne mesure pas un avantage de prévision. Aucun changement de modèle ni réserve.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2017_19 BTC_2020_21 TWIN.npz` sur archives et banque indiquées. Double rejeu identique : `3e58c231f961a813991c1d1692263ec5cdb7f8ec58186d3feb92896b69e37cc3`.