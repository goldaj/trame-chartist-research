# D1-374 · AUCTIONLEGACY : l’ancienne API retrouve les adjudications, pas leur heure de diffusion

Sur les deux adjudications de 2021 du titre 91282CDJ7, l’[ancienne API Fiscal Data](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) renvoie deux lignes et concorde exactement avec les [PDF vérifiés en H1](../20261208_s3r_exotic_auctionclock/REPORT.md), ratios 2,35 et 2,43. La v2 ne renvoie aucune ligne pour ce titre quand on filtre sur l’année de `record_date` 2021. Ce résultat porte uniquement sur ce filtre et ce titre, pas sur la couverture générale de l’API.

L’ancienne API indique une échéance compétitive à 13 h ET et non compétitive à 12 h ET, pas la réception ou la publication des résultats. Elle fournit en revanche deux noms de résultats XML distincts, `R_20211109_1.xml` et `R_20211208_2.xml`. Ils n’ont pas été ouverts dans ce cycle. Les dates PDF restent la seule indication de diffusion vérifiée ; une éventuelle jointure quotidienne doit garder un délai conservateur, pas rejouer le résultat à l’heure de clôture. Aucun ajustement ou score BTC.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_d1/auctionlegacy_d1_374.py), [empreintes et agrégats](metrics.json). Deux relectures identiques. `python research/s3r_d1/auctionlegacy_d1_374.py` nécessite les PDF de H1-458 et Poppler ; `--fetch` charge les deux réponses API bornées. Réserve fermée.
