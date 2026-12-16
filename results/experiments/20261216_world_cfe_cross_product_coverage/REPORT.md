# WORLD — Parmi les contrats CFE, le crédit HY est le meilleur historique distinct à qualifier

Inventaire des **1 260 séances 2017–21** du [CSV CFE officiel](https://www.cboe.com/markets/us/futures/market-statistics/historical-data/futures), avec reproduction exacte du panel VX précédent. Les chiffres ci-dessous requièrent un volume **et** un intérêt ouvert positifs le même jour.

| Famille CFE | Séances positives sur les deux champs | Premier / dernier jour positif |
|---|---:|---|
| VX | 1 260 | 03/01/2017 → 31/12/2021 |
| Crédit haut rendement (HY) | **766** (252 en 2020 et 252 en 2021) | 08/11/2018 → 31/12/2021 |
| Crédit investment grade (IG) | 442 (125 et 251) | 09/11/2018 → 31/12/2021 |
| Ancien Bitcoin CFE | 383 | 11/12/2017 → 19/06/2019 |
| Mini-VIX (VXM) | 353 | 10/08/2020 → 31/12/2021 |
| Future de volatilité Treasury 10 ans | **1** | 31/10/2017 |
| Futures de volatilité or et Nasdaq 100 | **0** | champs vides partout sur ce fichier et ce lot |

Les 817 zéros de volume Treasury ne sont pas des champs vides, et ne doivent pas être convertis en valeur manquante sans règle explicite. Ce relevé ne dit rien sur la disponibilité des **indices** TYVIX, GVZ ou VXN. Le démarrage observé de VXM correspond au [lancement CFE](https://cdn.cboe.com/resources/release_notes/2020/Update-Cboe-Mini-VIX-Futures-Product-Launch-.pdf). Le crédit HY est un candidat de participation du marché du crédit, pas un spread d’obligation ni une prévision. Il faut d’abord établir la convention de rapport et tester le décalage d’édition, puis comparer au témoin IG sur le même support (sans assimiler ses zéros à une absence de fichier).

Pas de fit, de marché après 2021, ni de redistribution du CSV. [Protocole](PROTOCOL.md) · [Code](check.py) · [Empreinte et comptes](results.json).
