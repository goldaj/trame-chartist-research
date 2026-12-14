# Le calendrier WEI ne localise pas mieux les erreurs horaires de CUT

Fenêtre principale **24 h** après le garde de minuit New York du lendemain. Le plafond suppose que toutes les erreurs couvertes sont réparées sans aucun dommage, avec accès aux réponses. Ce n’est pas un score de prévision.

| Année | CUT / origines | Éditions | Heures couvertes / erreurs | Plafond réel | Médiane placebo | Placebos ≥ réel |
|---|---|---:|---:|---:|---:|---:|
| 2020 | 56,819 % / 8 760 | 74 | 1 776 / 774 | 65,628 % | 65,589 % | 31,54 % |
| 2021 | 53,813 % / 8 759 | 99 | 2 376 / 1 096 | 66,319 % | 66,382 % | 82,62 % |

À 24 h, le nombre d’heures est identique dans tous les témoins. Mais 15 strates sur 19 en 2020 et 19 sur 26 en 2021 ont un seul placement possible (rythme de publication régulier) : le témoin est surtout informatif sur les décalages et absences, pas sur l’importance du rythme hebdomadaire en soi. À 12 h, le témoin égale ou dépasse le réel dans 51,86 % et 91,11 % des tirages ; à 48 h dans 30,96 % et 26,66 %, avec support qui varie à cause des fenêtres qui se recouvrent. Pas d’enrichissement transférable sur 2020→2021. Aucun test des **valeurs** du WEI à ce stade.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py ALFRED_RELEASE_TXT CUT_NPZ`. Inputs vérifiés et antérieurs à 2022 pour la partie marché, pas de fit, ni de prix/scores par cas publiés.