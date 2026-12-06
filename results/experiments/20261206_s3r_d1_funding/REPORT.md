# D1-80 · FUNDING

**Le financement historique du perpétuel n’améliore pas la prévision du spot.** Le modèle obtient **54,26 % contre 54,52 %** sur les 1 826 jours officiels. Sur les **365 jours 2021 ajustables**, 54,35 % contre 55,70 % (−1,35 point ; IC mensuel apparié 95 % [−4,61 ; +2,08]). Il bat le témoin qui ajuste à partir du prix seul sur ce sous-ensemble, mais pas TWIN sans correction ni le témoin des taux décalés de façon établie. Un seul pli a de quoi calibrer, donc pas de gain robuste possible avec cette couverture.

| Variante | Sur les 1 826 origines | Sur jours ajustables | Brier ajustable |
|---|---:|---:|---:|
| TWIN seul | 54,52 % | 55,70 % | 0,249911 |
| Taux réglés du perpétuel BTCUSDT | 54,26 % | 54,35 % | 0,250212 |
| Taux retardés de sept jours supplémentaires | 53,84 % | 52,38 % | 0,250277 |
| Même correction à partir des variations spot | 53,74 % | 51,85 % | 0,251481 |

Source : [archives publiques Binance](https://github.com/binance/binance-public-data), **24 mois** entre janvier 2020 et décembre 2021, **2 193 taux validés, 731 journées à trois règlements**, 23 304 octets avec empreintes. Trois fichiers 2019 demandés retournent 404 ; pas d'affirmation sur l'existence des taux à l'époque. Taux du dérivé USDⓈ-M séparés des prix spot. La disponibilité borne le dernier jour utilisé à au moins un jour avant l'origine. Sur 702 jours disposant des fenêtres, 365 utilisent effectivement les corrections ; les autres restent sur TWIN. Aucun prix, aucun ordre, aucun règlement de frais ni calcul de rentabilité.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_80_FUNDING.md) · [Code](../../../research/s3r_d1/funding.py) · [Agrégats et empreintes des archives](metrics.json). Fixtures causalité, échelle et trou passées et replay exact sur les captures vérifiées. Une erreur de chaîne du fichier a été corrigée avant le premier chargement. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.funding --private funding_sources --out daily80` ; `--fetch` uniquement pour constituer les archives. Réserves intactes.
