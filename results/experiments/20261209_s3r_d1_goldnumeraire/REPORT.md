# D1-719 GOLDNUMERAIRE · Lire Bitcoin en onces d'or
 
**51,460 %** avec la grammaire lue en onces PAXG, contre **50,882 %** avec les mêmes champs en USDT et **55,466 %** pour TWIN sur les mêmes 334 jours. Gain de **+0,577 point** face à la lecture USDT seule, très incertain (IC95 % mensuel **−3,287 à +4,990**), et **−4,006 points** face au modèle de référence (−7,773 à −0,469). Pas de raison de remplacer le numéraire de travail.

Même Bitcoin, autre unité : `BTC/PAXG = (BTC/USDT)/(PAXG/USDT)` sur la même place Binance. Chaque PAXG est adossé à une once troy d'or fin selon [Paxos](https://www.paxos.com/assets/paxg), mais son prix de marché n'est pas le fixing LBMA ni une mesure directe de l'or physique. Le quotient annule la devise de cotation dans les unités, pas d'éventuels décalages de transactions. **La variable à prévoir reste la direction du BTC/USD Bitstamp.** Les comparaisons portent sur les mêmes origines et pas sur un changement de définition de la cible.

| Lecture | J+1 apparié | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,466 % | 0,250178 | — |
| BTC/PAXG | 51,460 % | 0,252273 | 25 / 38 |
| BTC/USDT | 50,882 % | 0,251168 | 14 / 29 |
| Or seul | 49,989 % | 0,252707 | 24 / 42 |
| BTC et or séparés | 48,149 % | 0,254442 | 27 / 51 |
| Ratio, or retardé de sept jours | 52,604 % | 0,252718 | 25 / 34 |

Le changement de dénominateur modifie le signe du dernier jour disponible sur 36 des 461 fenêtres complètes (**7,81 %**). Clôtures UTC échantillonnées sur des heures achevées, dernière entrée un jour avant l'origine. Sur les 1 826 dates, les non-éligibles gardent TWIN : 53,716 % pour le modèle converti, TWIN 54,521 %. [Version H+1](../20261209_s3r_exotic_goldnumeraire/REPORT.md).

Source : [archives spot Binance](https://github.com/binance/binance-public-data/blob/master/README.md), 16 ZIP horaires PAXG/USDT de septembre 2020 à décembre 2021 dans `gold803/source`, avec CHECKSUM (552 059 octets). [Listing officiel](https://www.binance.com/fr/support/announcement/detail/a8971e79c00f4350b1ab27c449e1f049) : PAXG/USDT à partir du 28 août 2020. 11 661 heures d'or à volume positif, 4 barres sans volume, 5 rejetées par les contrôles d'intégrité temporelle ou OHLC. Tolérance d'âge maximale 6 heures, aucun remplissage depuis le futur ; empreintes BTC/USDT et PAXG/USDT dans les métriques. Les rangs et rendements rapportés à la somme des variations absolues utilisent uniquement les clôtures disponibles. Même seuil BTC et modèles fixés avant essai. Fenêtre exploratoire courte, aucune validation indépendante, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/goldnumeraire_803_719.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldnumeraire_803_719.py D1 daily719/a`.
