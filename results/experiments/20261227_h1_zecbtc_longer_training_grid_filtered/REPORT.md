# ZEC/BTC horaire : historique long et taille appariée

**Nouveau corpus 2018 qualifié sur une grille stricte ; allonger l'entraînement ne confirme pas le faible gain H1 relatif.** 12 nouveaux ZIP/CHECKSUM Binance spot ZECBTC H1 2018, quatre 2019 déjà épinglés, BTC/USD natif 16 fichiers. Le [gate initial](../20261227_h1_zecbtc_longer_training/SOURCE_GATE.md) s'est interrompu avant fit : 43 ouvertures hors grille en février2018, 3 clôtures prématurées sur grille et 104 ouvertures exactes manquantes. Nouveau protocole distinct gelé avant calcul : métadonnées hors grille/durée rejetées avant lecture des champs OHLC, aucune imputation, 8653/8760 heures valides en 2018, 2916/2928 en 2019, 11569 au total. 8341 origines contiguës 2018 après chauffe. 1374 TRAIN SHORT août/sept2019, LONG 9715, MATCH 1374 dernières heures admissibles 2018. Même DEV 1337 heures novembre/décembre2019, mêmes cibles et règles. 

| Cible | TRAIN | n | LAST | OWN | OTHER | DETAIL | LAG | OTHER-ONLY |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTCUSD | SHORT | 1374 | 56.480 % | 56.480 % | 56.480 % | 57.069 % | 54.024 % | 51.693 % |
| BTCUSD | LONG | 9715 | 56.480 % | 56.480 % | 56.480 % | 56.480 % | 56.480 % | 48.307 % |
| BTCUSD | MATCH | 1374 | 56.480 % | 56.480 % | 56.480 % | 51.839 % | 54.493 % | 48.307 % |
| ZECBTC | SHORT | 1374 | 53.487 % | 51.518 % | 50.990 % | 51.039 % | 50.431 % | 50.080 % |
| ZECBTC | LONG | 9715 | 53.487 % | 52.225 % | 53.487 % | 52.518 % | 51.893 % | 50.080 % |
| ZECBTC | MATCH | 1374 | 53.487 % | 50.708 % | 53.487 % | 50.547 % | 51.115 % | 50.080 % |

**Conclusion.** BTC DETAIL SHORT57,069 %, LONG56,480 %, MATCH51,839 % ; LONG ne change plus aucune décision LAST (56,480 %) et l'écart SHORT→LONG ne donne pas de gain. MATCH est inférieur avec borne négative vs LAST et SHORT. LAG BTC LONG56,480 contre SHORT54,024 (+2,456 pp, borne descriptive +0,707), mais n'est que le retour vers LAST : 0 changement. Sur ZEC/BTC, OTHER LONG/MATCH53,487 % contre OTHER SHORT50,990 %, borne +0,528 pp, mais exactement LAST ; DETAIL LONG52,518 % vs SHORT51,039 %, borne négative. 
Le contrôle à effectif égal aide à distinguer histoire et taille ; les périodes ne sont pas un échantillon aléatoire du marché, et plus de données ne produit pas automatiquement une meilleure décision. Le gain faible de DETAIL en SHORT ne se transporte pas au TRAIN plus long. Ne pas modifier le choix de période selon DEV. Les deux numéraires et marchés restent différents, aucune preuve de disponibilité historique effective ou de performance live.

Protocole avant fit `98b38070c83840081e91e36f113030072ed8a24c`. Deux sorties identiques Python/NumPy, SHA des sources : 16 ZIP ZEC +16 JSON BTC =32 fichiers prix (avec 16 CHECKSUM associés), contrôle de grille, filtre causal, score SHORT reproduit exactement ; source gate initial distinct sans fit. Reproduction : python runner.py BTC_2018_T1T2 BTC_2018_T3 BTC_2018_T4 BTC_H1_2019 ZEC_H1_2018 ZEC_H1_2019. Agrégats/hash sans publier prix ou poids. CUT historique non apparié, aucun 60% confirmé, aucune réserve 2022–26 ni promotion, ni conseil financier.
