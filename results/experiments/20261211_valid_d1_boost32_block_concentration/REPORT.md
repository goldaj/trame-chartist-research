# VALID · Le gain du boosting à 32 stades est surtout en 2018

Le bras figé de [D1-1209](../20261211_s3r_d1_h1_sixhour_typed_expiry_boost/REPORT.md) corrige **120** décisions TWIN mais en dégrade **104** sur les 1 826 jours. Effet global **+0,772 point**. À poids fixes, **2018 seule apporte +0,865 point** au total (34 réparations et 18 erreurs nouvelles). Hors 2018 : **55,189 % contre 55,340 %** pour TWIN, sur les mêmes 1 461 jours ; en nombre de cas, 86 corrections et 86 nouvelles erreurs.

Sur 60 mois, l'effet pondéré est positif dans **32**, négatif dans **21**, nul dans **7**. Retirer les trois mois les plus favorables laisse **55,218 % contre 55,084 %**, un écart brut de 0,134 point. Ce retrait est un scénario de sensibilité, pas une nouvelle validation. Le TRAIN court ne reproduit pas le gain global. Ne pas promouvoir la variante sur ce lot, ni isoler 2018 comme stratégie rétrospective.

Aucun modèle réajusté, deux relectures des sorties locales. `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_d1_boost32_block_concentration.py PREVISIONS_D1_1209`. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).