# WORLD · Brent : deux petits gains directionnels, aucune preuve robuste

Cible : prochaine impression de la série [EIA/FRED DCOILBRENTEU](https://fred.stlouisfed.org/series/DCOILBRENTEU), ni contrat Hyperliquid ni historique temps réel. 1 780 impressions non manquantes jusqu'au 2021-12-24 dans le fichier, 1 005 apprentissages 2015–18. Modèles gelés fin 2018.

| Lot | Rendements seuls | Boucle stricte | Boucle libre | Persistance |
|---|---:|---:|---:|---:|
| 2019–20 (503 observations) | 48,496 % | 50,095 % | 48,125 % | 49,071 % |
| 2021 (249 observations) | 48,555 % | 51,174 % | 47,856 % | 49,898 % |

La variante stricte répare 29/13 décisions et en dégrade 21/9. Gains appariés +1,598/+2,619 points, mais IC mensuels **[−0,416 ; +3,501]** et **[−1,569 ; +7,920]**. Brier légèrement pire en 2019–20 (0,255321 contre 0,254607), légèrement meilleur en 2021 (0,250630 contre 0,251435). Cette piste mérite une vérification d'horloge avant toute interprétation, pas un changement de référence. Aucun réglage après ces résultats.

L'archive donne les jours des observations, pas les premières publications ni leur vintage. La persistance est ici une prévision binaire dure et son Brier n'est pas comparable à une persistance calibrée. Rejouer `python check.py ../20261215_world_gld_epoch_pool/check.py fichier-Brent.csv`. Code et agrégats seulement ; réserve fermée.
