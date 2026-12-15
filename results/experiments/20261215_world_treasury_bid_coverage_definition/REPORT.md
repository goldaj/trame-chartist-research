# WORLD — Compter les allocations de la Fed dans le ratio inverse quatre variations sur onze

Sur **12 XML compétitifs du nominal 10 ans américain en 2021**, tous vérifiés à l’octet près, la définition qui reproduit `BidToCoverRatio` est **(demandé total − demandé SOMA) / (accepté total − accepté SOMA)**. SOMA est ici le portefeuille de la Fed. La définition apparaît aussi dans les sous-totaux du [communiqué du 12 janvier 2021](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210112_3.pdf).

| Convention | Ratios exacts à deux décimales | Signes opposés sur 11 variations | Écart maximal de ratio |
|---|---:|---:|---:|
| Total hors SOMA | 12 / 12 | 0 | 0,00 |
| Compétitif seul | 10 / 12 | 0 | 0,01 |
| Total incluant SOMA | 0 / 12 | **4** | **0,51** |

Dans les douze XML, les montants acceptés des trois groupes (primary dealers, directs, indirects) s’additionnent exactement au total compétitif. Pour une part indirecte, prendre **accepté indirect / accepté compétitif**, pas le total émis. Conserver les allocations SOMA séparées si elles sont étudiées comme autre variable, et horodater à la diffusion déclarée. Le ratio officiel et sa variation ne mesurent pas la surprise face aux attentes du marché. Aucun score BTC ni réserve.

Rejeu : créer un dossier de cache XML vide, puis `python check.py index.json cache_xml` avec l’[index épinglé](../20261215_world_treasury_ten_year_2021_index/metrics.json). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
