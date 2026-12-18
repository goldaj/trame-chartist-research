# BTC J+1 — la fenêtre new-yorkaise nominale n’aide pas

[Protocole](PROTOCOL.md) fixé avant calcul au commit `af1d44a02ff1ab21853ad20ab2bfe33dd039677d`. Précontrôle du marqueur de minuit passé, y compris les dates de changement d'heure ; fenêtre nominale calée à 13 h 30 UTC en été ou 14 h 30 UTC en hiver. Ce n'est pas un test de séances actions réellement ouvertes (aucun calendrier boursier ajouté). 1 092 dates d'ajustement, 731 en MONITOR 2020/21 ; 731 étiquettes reconstruites à l'identique depuis les clôtures indépendantes.

| Bras | Total | 2020 | 2021 | Réparations / dégradations | Borne inf. 95 %, pp vs TWIN |
|---|---:|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — | — |
| Socle statique | 51,729 % | 54,004 % | 49,299 % | 119 / 136 | −7,811 |
| New York nominal | 50,270 % | 51,957 % | 48,510 % | 117 / 146 | −9,365 |
| UTC fixe | 51,202 % | 53,530 % | 48,750 % | 117 / 138 | −8,384 |
| New York, trois heures plus tôt | 49,394 % | 50,193 % | 48,496 % | 113 / 148 | −10,131 |

La phase nominale bat la phase locale décalée, mais perd face à la fenêtre UTC fixe, au socle et à TWIN dans les deux années. **Aucune promotion.** Il n'y a pas de raison de retoucher l'horloge sur ces mêmes dates ; un futur test de l'ouverture actions devrait d'abord qualifier son calendrier historique.

[Code](run.py), [métriques](metrics.json), deux exécutions strictement identiques. SHA-256 du code exécuté : `9e1ac28e8c1811d9bc8d444e8a8fa52ad0233712c7100aa6321fb16154569ddb`, métriques : `26cbf6840225b578b3d4144fb4f9537e899e528b5bdaef05e68f5466a5b846e5`. Aucun prix ou poids individualisé publié, réserve 2022–26 fermée.
