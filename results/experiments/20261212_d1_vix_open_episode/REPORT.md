# J+1 : l’épisode VIX ouvert perd face à TWIN ; la pente simple reste exploratoire

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Grammaire et horloge](../20261212_gram_vix_inversion_area/REPORT.md). **786 dates communes** de 2018 à 2021, entrainement cumulatif de 194 à 781 dates, sept jours d'embargo. Cibles Bitstamp reconstruites sur clôtures UTC. Préfixes du solde vérifiés avec le parseur et retournement des labels par pli sans effet sur l'apprentissage de ce pli.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,548 % | 0,245344 | – |
| Solde d’amplitude ouvert | **54,165 %** | 0,244659 | 38 / 40 |
| Solde de signes ouvert | 55,231 % | 0,244577 | 11 / 11 |
| Solde d’amplitude retardé | 55,112 % | 0,244822 | 30 / 27 |
| Sans VIX, calibration commune | 56,001 % | 0,244329 | 29 / 20 |
| Pente fraîche simple, témoin | 56,633 % | 0,244237 | 22 / 10 |

Le candidat perd **1,383 point** ; le témoin pente simple gagne **1,084 point** brut mais son IC apparié mensuel est **[−0,047 ; +2,311]** contre TWIN. Il n'est pas non plus établi que ce témoin surpasse la calibration commune : le contraste ci-dessus est contre TWIN, pas un test de ce différentiel. Avec repli au reste des 1 826 jours, pente simple **55,046 %** contre 54,521 %. Ne pas réoptimiser sur ce lot ni ouvrir la réserve. Aucun score de 60 % atteint ni valeurs Cboe redistribuées.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_vix_open_episode/check.py results/experiments/20261212_gram_vix_inversion_area/check.py PRÉFIXE_CBOE`.