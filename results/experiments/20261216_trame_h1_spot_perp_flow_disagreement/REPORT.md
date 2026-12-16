# BTC H+1 : la divergence de flux spot/perpétuel ne bat pas CUT

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](metrics.json)

Sur **2 786 heures** d’avril et juillet 2020/2021, jours ordinaires inclus, le modèle avec écart entre les flux agressifs spot et perpétuel fait **54,54 %** de précision équilibrée contre **55,22 %** pour CUT. Il corrige 50 décisions du repère mais en dégrade 68. Il fait moins bien que CUT dans les deux années, et moins bien que le témoin retardé dans le total. La moyenne des flux et le témoin d’activité sont essentiellement à égalité avec CUT.

| Variante | 2020 | 2021 | Ensemble | Corrections / erreurs ajoutées |
|---|---:|---:|---:|---:|
| CUT local | 57,65 % | 52,84 % | 55,22 % | 0 / 0 |
| Activité sans signe | 57,83 % | 52,69 % | 55,22 % | 42 / 40 |
| Flux moyen | 57,89 % | 52,62 % | 55,22 % | 41 / 39 |
| Flux spot seul | 57,67 % | 52,49 % | 55,04 % | 39 / 43 |
| Flux perpétuel seul | 57,97 % | 52,38 % | 55,13 % | 47 / 47 |
| Moyenne et divergence | 56,63 % | 52,54 % | 54,54 % | 50 / 68 |
| Flux décalés de 24 h | 56,87 % | 52,45 % | 54,63 % | 61 / 74 |

**Périmètre réel.** 718 heures TRAIN, toutes en janvier 2020 : l’archive des perpétuels a renvoyé 404 sur les trois mois 2019 prévus et le spot d’octobre 2019 n’a pas abouti lors de l’acquisition. Aucun remplacement de mois. MONITOR : 2 786 heures communes sur 2 904 prévues (1 386 + 1 400). Les deux flux utilisent une bougie achevée au moins une minute avant l’origine et un couple commun 24 h plus tôt. Le seul enregistrement à durée non horaire (spot, 25 avril 2021 à 04:00 UTC, 58,146 s) est exclu d'après le critère préétabli, pas imputé. L’archive [Binance](https://github.com/binance/binance-public-data#data-information) décrit les horodatages de l’échange, pas la réception historique de notre client, et peut être révisée.

Ce test ordinary-day ne dépend plus des seuls premiers de mois, mais le TRAIN d’un seul mois borne la conclusion. Aucun réglage à partir de ces résultats, aucune ligne individuelle publiée et pas d’accès à la réserve 2022–2026. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <cache CUT> <dossier archives>` avec les noms `spot-BTCUSDT-1h-YYYY-MM.zip` et `futures-um-BTCUSDT-1h-YYYY-MM.zip`, plus les fichiers `.CHECKSUM` correspondants.
