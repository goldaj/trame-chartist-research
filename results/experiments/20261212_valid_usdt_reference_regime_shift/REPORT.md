# VALID — Allonger l'historique USDt ajoute surtout un régime plus volatil

[Protocole](PROTOCOL.md) `6767ea4`. `python check.py <lot 2017–2020> <lot 2020–2021>` (lots décrits et empreintes vérifiées dans [WORLD](../20261212_world_usdt_reference_early_extension/REPORT.md)). Les 1 825 fixings sont consécutifs ; le groupement est par date de fixation, non par étiquette. 2017 commence le 2 janvier (première étiquette : 1er janvier).

| Année | Jours / variations intra-annuelles | Écart absolu médian (pb) | P90 (pb) | Niveau ≥10 / ≥50 pb | Variation ≥10 / ≥50 pb |
|---|---:|---:|---:|---:|---:|
| 2017 | 364 / 363 | 41,351 | 318,570 | 318 / 163 | 298 / 144 |
| 2018 | 365 / 364 | 15,580 | 183,255 | 225 / 108 | 213 / 51 |
| 2019 | 365 / 364 | 20,771 | 92,752 | 278 / 90 | 203 / 25 |
| 2020 | 366 / 365 | 7,177 | 17,934 | 129 / 2 | 75 / 4 |
| 2021 | 365 / 364 | 3,807 | 11,001 | 48 / 0 | 17 / 0 |

À seuil fixé de 10 pb, **75,0 %** des niveaux 2017–2019 sont actifs contre **13,2 %** en 2021 ; côté variation, **65,4 %** contre **4,7 %**. Un décodeur entraîné sur le vieux volume de données verra en 2021 un alphabet effectivement beaucoup plus souvent au repos. Plus de jours ne signifie pas plus de jours comparables.

Avant une future comparaison de durées, mesurer couverture et répartition de chaque mot sur un support identique. Pour isoler le codage, opposer seuil physique (10 pb) et écart relatif à un quantile glissant calculé exclusivement sur le passé, sans recalibrer sur 2021. Aucun gain BTC, aucune causalité ni heure de première diffusion établie : variations de marché et évolution de couverture du fournisseur ne sont pas séparées. La réserve n'a pas été ouverte.
