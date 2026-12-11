# Binance H+1 : le 61,87 % ne se réplique pas

[Code exact du premier pilote](../20261211_h1_binance_quantity_guard_pilot/run.py), SHA-256 `91bc98fde1896d4763dd7c57988216c7f30101eec1acebdade6abadda77374ab`, sans retouche, sur les [cinq nouvelles dates gelées](../20261211_world_binance_oi_replication_panel/PROTOCOL.md). Les trous réduisent la cohorte commune à **97 heures**. Marge de deux heures inchangée, disponibilité réelle non attestée. TWIN et la réserve ne sont pas concernés.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 52,38 % | 0 / 0 |
| Quantité | 46,68 % | 15 / 19 |
| Notionnel | 45,75 % | 12 / 18 |
| Quantité retardée | 48,76 % | 16 / 18 |
| Marquage seul | 47,62 % | 27 / 30 |

Le notionnel perd **6,63 points** contre CUT (le premier lot indiquait +2,48), et reste inférieur si l'on retire n'importe lequel des cinq jours. **Aucune réplication du 61,87 % : fermer ce mécanisme, sans retoucher les seuils sur dix jours.** Pas de résultat confirmatoire ou de changement de repère H+1.

Rejeu `PYTHONPATH=. python results/experiments/20261211_h1_binance_quantity_guard_pilot/run.py cache-replication`. [Résultats agrégés et empreintes](results.json), source Binance Vision ; statistiques dérivées sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), recherche non commerciale. Aucun prix, signal par cas, usage en production ou donnée 2022–26.
