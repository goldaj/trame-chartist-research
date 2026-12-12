# WORLD — Raccordé 750 séances de taux et d'enquête entre 2018 et 2020

[Protocole](PROTOCOL.md) aa32c01. [CSV réel officiel Treasury 2011–2020](https://home.treasury.gov/system/files/276/par-real-yield-curve-rates-2011-2020.csv), HTTP 200, 86 782 octets, SHA `9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c`. Correspondance sans divergence avec les XML sur **751 dates 2015–17**. Sur 2018–20, les ensembles de dates nominales et réelles sont identiques, sans interpolation.

| Année | Séances communes | Médiane nominal−TIPS−SPF |
|---|---:|---:|
| 2018 | 249 | −16 pb |
| 2019 | 250 | −46 pb |
| 2020 | 251 | −55 pb |

Treize éditions sont portées (dont le dernier communiqué 2017) ; âge maximal 128 jours. **741/749 transitions** suivent exactement la variation de la compensation car CPI SPF ne change pas. Huit mises à jour changent la contribution du chiffre d'enquête, deux changent le signe codé du contraste dont une inversion stricte. La médiane 2021 [est +7 pb](../20261212_world_spf_tips_common_support/REPORT.md), d'où nécessité de tester le transfert hors période, sans appliquer de signe universel. Le raccord ne certifie pas l'heure historique de diffusion. `python check.py` depuis racine des téléchargements épinglés, aucun BTC, ajustement ou réserve.
