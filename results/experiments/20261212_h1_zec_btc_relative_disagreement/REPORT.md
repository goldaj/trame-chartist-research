# H+1 : ZEC n’améliore pas la direction du BTC

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Empreintes et couvertures](sources.json). Les 12 mois 2021 Binance Vision ZEC/USDT ont cette fois répondu : **8 743 heures valides**, **358 jours UTC complets**, quatre lignes hors règle mises en quarantaine. Il s’agit du spot Binance, pas du produit natif Hyperliquid. Le module [de récupération](../../../research/trame_parallel/zec_h1_public_2021_recovery.py) valide les empreintes des archives. Le nouveau support inclut novembre et décembre qui avaient manqué au premier audit.

| Bras sur 4 401 heures appariées | Précision équilibrée | Brier | Corrigées / ajoutées vs CUT |
|---|---:|---:|---:|
| CUT | 54,955 % | 0,247830 | – |
| BTC seul, même garde | 54,356 % | 0,247821 | 643 / 670 |
| Désaccord BTC–ZEC | 54,062 % | 0,247736 | 607 / 647 |
| Désaccord retardé d’une heure | 54,442 % | 0,247821 | 612 / 635 |

**4 154 heures TRAIN**. Le désaccord strict intervient sur 987 origines (22,43 %). L'écart vs CUT est −0,893 point, IC mensuel [−3,115 ; +1,369]. Le Brier un peu plus faible ne se traduit pas par une meilleure direction ; le témoin retardé est meilleur sur ce dernier critère. Aucun signal retenu, aucune réserve ouverte, aucun ordre.

Rejeu : lancer le récupérateur dans un dossier de données local et envoyer sa sortie dans un manifeste ; les empreintes de `sources.json` figent le lot évalué. Depuis le checkout TRAME : `PYTHONPATH=. python results/experiments/20261212_h1_zec_btc_relative_disagreement/check.py DOSSIER MANIFESTE`.

Données de marché fournies par [Binance Public Data](https://github.com/binance/binance-public-data). Agrégats ZEC dérivés pour recherche non commerciale, [conditions Binance](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ; aucun prix brut ni choix individuel redistribué. Le code est distinct des données sources.
