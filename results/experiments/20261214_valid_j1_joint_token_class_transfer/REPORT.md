# VALID · Le cube perd son classement plus qu’il ne change de vocabulaire

Même essai BTC/ETH/PAXG (116 jours TRAIN fin 2020, 357 jours MONITOR 2021). La distribution des signes joints change modérément (distance de variation totale **6,42 %**), et **6,90 %** seulement des symboles observés en suivi sont hors des huit cases assez représentées dans TRAIN et MONITOR (au moins 20 occurrences par classe et période). Mais **4 de ces 8 cases** changent le signe du rapport de vraisemblance, représentant **35,05 %** des heures de suivi.

| Score du token journalier | AUC TRAIN | AUC MONITOR |
|---|---:|---:|
| Facteurs | 0,580 | 0,519 |
| Couple BTC/ETH + PAXG séparé | 0,580 | 0,469 |
| Cube des trois signes | **0,667** | **0,479** |

Le quartile du cube qui regroupait **82,76 % de hausses** dans l’ajustement n’en a plus que **50,54 %** en suivi, tandis que son quartile bas passe **48,28→53,93 %**. Ces comparaisons par quartile utilisent ceux définis en TRAIN. Ne pas traiter les heures d’une même cible comme des observations indépendantes ni les pentes MONITOR comme un modèle exploitable. Le problème sur ce lot est plus profond que des symboles jamais vus ; conserver une information observable sur le changement de régime aurait plus de sens que grossir la table de correspondance. Aucune réserve ni seuil optimisé. Rejeu `python run.py TWIN_NPZ ZIP_BTC ZIP_ETH_2020 ZIP_ETH_2021 ZIP_PAXG ZIP_ETH_JUIL2021`.
