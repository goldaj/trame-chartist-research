# Binance H+1 : la quantité ne confirme pas ; le notionnel est fragile

[Pilote gelé sans fit](PROTOCOL.md), cinq journées, **99 heures communes** après marge hypothétique de deux heures. Références et étiquettes Bitstamp vérifiées ; le test est historique exploratoire, pas une preuve de l'heure réelle de réception.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 59,39 % | 0 / 0 |
| Quantité d’intérêt ouvert | 54,58 % | 18 / 23 |
| Notionnel d’intérêt ouvert | 61,87 % | 19 / 16 |
| Quantité retardée | 50,43 % | 13 / 22 |
| Marquage seul | 57,77 % | 32 / 34 |

Le candidat quantité est inférieur à CUT. Le témoin notionnel passe 60 % **uniquement sur ce petit lot exploratoire**, et le gain disparaît si l'on retire le 1er septembre 2020 (**−6,38 points** par rapport à CUT), ou le 31 décembre 2021 (**−0,79 point**). Il [contient le prix](../20261211_valid_binance_oi_mark_clock/REPORT.md), ce n'est pas la preuve d'un signal indépendant. Figer cette règle telle quelle comme diagnostic pour un prochain lot pré-2022 non lu, ni retouche sur ces cinq jours ni ouverture de la réserve ; aucun seuil atteint dans la campagne générale, aucune promotion et aucune utilisation en production.

Rejeu `PYTHONPATH=. python results/experiments/20261211_h1_binance_quantity_guard_pilot/run.py cache` avec l'[archive épinglée](../20261211_world_binance_metrics_first/REPORT.md). Attribution : Binance Vision ; statistiques dérivées sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les conditions de la source, recherche non commerciale. Aucun prix ni résultat par cas redistribué.
